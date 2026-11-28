"""Generate the sound-effect library with ElevenLabs Sound Effects v3 through WaveSpeed ($0.002 per billed second).

Each sound in assets/sfx/library.json is submitted ONCE: the prediction id is logged to assets/sfx/ledger.json right
after submission and a name that already has an id is never submitted again (a failed download is re-polled with
--resume).  Original generated sounds, so there is no existing recording for Content ID to match.

usage:
  python tools/sfx_gen.py                 # submit every sound that has no file and no ledger entry, then download
  python tools/sfx_gen.py --only boom,pop # restrict to these names
  python tools/sfx_gen.py --resume        # only poll / download entries already in the ledger
  python tools/sfx_gen.py --dry           # print what would be submitted and the cost"""
import argparse, json, math, os, pathlib, sys, time, concurrent.futures as cf
import requests

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENV = dict(l.split("=", 1) for l in (ROOT / ".env").read_text().splitlines() if "=" in l and not l.startswith("#"))
KEY = (os.environ.get("WAVESPEED_AI_API_KEY") or ENV["WAVESPEED_AI_API_KEY"]).strip()
H = {"Authorization": f"Bearer {KEY}"}
SUBMIT = "https://api.wavespeed.ai/api/v3/elevenlabs/sound-effects-v3"
RESULT = "https://api.wavespeed.ai/api/v3/predictions/{}/result"
DIR = ROOT / "assets" / "sfx"
LIB = json.loads((DIR / "library.json").read_text(encoding="utf8"))
LEDGER = DIR / "ledger.json"

ap = argparse.ArgumentParser()
ap.add_argument("--only", default=None)
ap.add_argument("--resume", action="store_true")
ap.add_argument("--dry", action="store_true")
a = ap.parse_args()
ledger = json.loads(LEDGER.read_text()) if LEDGER.exists() else {}
names = [n for n in LIB if not a.only or n in a.only.split(",")]


def save_ledger():
    LEDGER.write_text(json.dumps(ledger, indent=1))


todo = [n for n in names if not (DIR / f"{n}.mp3").exists() and n not in ledger]
cost = sum(math.ceil(LIB[n]["dur"]) * 0.002 for n in todo)
print(f"{len(todo)} to submit, about ${cost:.3f}", flush=True)
if a.dry:
    for n in todo:
        print(" ", n, LIB[n]["dur"], "s")
    sys.exit(0)

if not a.resume:
    for n in todo:
        e = LIB[n]
        body = {"prompt": e["prompt"], "duration": e["dur"], "loop": bool(e.get("loop", False)),
                "prompt_influence": e.get("influence", 0.5)}
        try:
            r = requests.post(SUBMIT, headers={**H, "Content-Type": "application/json"}, json=body, timeout=60)
            js = r.json() if r.headers.get("content-type", "").startswith("application/json") else {"raw": r.text}
        except requests.RequestException as ex:
            ledger[n] = {"error": str(ex), "submitted": "unknown"}
            save_ledger()
            print("submit error (not retried)", n, ex, flush=True)
            continue
        pid = js.get("data", js).get("id")
        ledger[n] = {"id": pid, "status": r.status_code, "dur": e["dur"]}
        if not pid:
            ledger[n]["response"] = js
        save_ledger()
        print("submitted", n, r.status_code, pid, flush=True)


def fetch(n):
    pid = ledger.get(n, {}).get("id")
    out = DIR / f"{n}.mp3"
    if not pid or out.exists():
        return n, "skip"
    for _ in range(200):
        try:
            r = requests.get(RESULT.format(pid), headers=H, timeout=60)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(6); continue
            d = r.json().get("data", {})
            st = d.get("status")
            if st == "completed" and d.get("outputs"):
                au = requests.get(d["outputs"][0], timeout=120)
                au.raise_for_status()
                out.write_bytes(au.content)
                return n, "ok"
            if st in ("failed", "cancelled", "timeout", "deleted"):
                return n, f"{st}: {d.get('error')}"
        except requests.RequestException as ex:
            time.sleep(6); continue
        time.sleep(2)
    return n, "gave up (use --resume)"


with cf.ThreadPoolExecutor(8) as ex:
    for n, st in ex.map(fetch, names):
        if st != "skip":
            print(f"{n:16s} {st}", flush=True)
            ledger.setdefault(n, {})["result"] = st
save_ledger()
