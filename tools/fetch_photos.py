"""Fetch freely-licensed photos from Wikimedia Commons.

usage: python tools/fetch_photos.py key "search terms" [key "search terms" ...]
       python tools/fetch_photos.py --list photos.json      ({"key": "search terms", ...})

Only Public Domain, CC0 and CC BY (any version) files are accepted (no ShareAlike / NonCommercial /
NoDerivatives), so the result is safe for monetised videos.  Saves assets/photos/<key>.jpg (max 1600 px)
and records author / licence / source in assets/photos/credits.json (shown as the small credit line).
"""
import json, re, sys, io, pathlib, html, time, requests
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "photos"
OUT.mkdir(parents=True, exist_ok=True)
API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "doggo-2d-blender/1.0 (programmatic educational video renderer)"}
OK = re.compile(r"^(public domain|pd|cc0|cc[- ]by[- ]\d(\.\d)?( [a-z]+)?|cc by \d\.\d|attribution)$", re.I)


def ok_license(meta):
    short = (meta.get("LicenseShortName", {}).get("value") or "").strip()
    s = short.lower()
    if any(b in s for b in ("sa", "nc", "nd", "gfdl", "fal")):
        if not s.startswith("public domain"):
            return None
    if s.startswith("public domain") or s.startswith("pd") or s.startswith("cc0") or s.startswith("cc by"):
        return short
    return None


def clean(t):
    t = re.sub(r"<[^>]+>", "", html.unescape(t or ""))
    return re.sub(r"\s+", " ", t).strip()


def search(q, n=40):
    r = requests.get(API, headers=UA, timeout=60, params={
        "action": "query", "format": "json", "generator": "search", "gsrsearch": f"{q} filetype:bitmap",
        "gsrnamespace": 6, "gsrlimit": n, "prop": "imageinfo", "iiprop": "url|size|extmetadata|mime",
        "iiurlwidth": 1600})
    r.raise_for_status()
    pages = r.json().get("query", {}).get("pages", {})
    return sorted(pages.values(), key=lambda p: p.get("index", 99))


def fetch(key, q, min_w=900):
    skip = 0
    if "#" in q:                       # "terms #2" -> take the 3rd acceptable result
        q, sk = q.rsplit("#", 1); q = q.strip(); skip = int(sk)
    for p in search(q):
        ii = (p.get("imageinfo") or [{}])[0]
        if ii.get("mime") not in ("image/jpeg", "image/png"):
            continue
        if ii.get("width", 0) < min_w:
            continue
        meta = ii.get("extmetadata", {})
        lic = ok_license(meta)
        if not lic:
            continue
        if skip > 0:
            skip -= 1
            continue
        url = ii.get("thumburl") or ii["url"]
        img = None
        for attempt in range(4):
            resp = requests.get(url, headers=UA, timeout=120)
            if resp.status_code == 200:
                try:
                    img = Image.open(io.BytesIO(resp.content)).convert("RGB")
                    break
                except Exception:
                    pass
            time.sleep(3 + attempt * 4)
        if img is None:
            print("  download failed", resp.status_code, p["title"])
            continue
        img.thumbnail((1600, 1600))
        img.save(OUT / f"{key}.jpg", quality=92)
        cred = {"title": p["title"], "author": clean(meta.get("Artist", {}).get("value")) or "unknown",
                "license": lic, "source": ii.get("descriptionurl"), "query": q}
        credits = json.loads((OUT / "credits.json").read_text(encoding="utf8")) if (OUT / "credits.json").exists() else {}
        credits[key] = cred
        (OUT / "credits.json").write_text(json.dumps(credits, indent=1, ensure_ascii=False), encoding="utf8")
        print(f"{key}: {p['title']} [{lic}] by {cred['author']}".encode("ascii","replace").decode())
        time.sleep(2)
        return True
    print(f"{key}: nothing suitable for '{q}'")
    return False


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--list":
        for k, q in json.loads(pathlib.Path(args[1]).read_text()).items():
            fetch(k, q)
    else:
        for k, q in zip(args[::2], args[1::2]):
            fetch(k, q)
