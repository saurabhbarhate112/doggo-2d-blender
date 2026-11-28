"""Storyboard sheets for a CUES-style video: one frame per shot + timecode + the narration under it.
usage: python tools/storyboard.py VIDEO WORDS_JSON [scale] [frac]
Writes out/storyboard_<video>_<n>.jpg (one sheet per ~40 shots)."""
import json, re, sys, subprocess, pathlib, textwrap
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[1]
video, words_json = sys.argv[1], sys.argv[2]
scale = float(sys.argv[3]) if len(sys.argv) > 3 else 0.3
frac = float(sys.argv[4]) if len(sys.argv) > 4 else 0.6
src = (ROOT / "videos" / video / "shots.py").read_text(encoding="utf8")
cues = [(n, float(t)) for n, t in re.findall(r'\("(\w+)", ([\d.]+)\)', src[src.index("CUES = ["):])]
end = float(re.search(r"END = ([\d.]+)", src).group(1))
spans = [(n, t, cues[i + 1][1] if i + 1 < len(cues) else end) for i, (n, t) in enumerate(cues)]
words = json.load(open(words_json))["words"]
FPS = 24000 / 1001
ats = [a + (b - a) * frac for _, a, b in spans]
out = ROOT / "out" / f"sb_{video}"
out.mkdir(parents=True, exist_ok=True)
B = r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
if "--norender" not in sys.argv:
    r = subprocess.run([B, "-b", "--factory-startup", "-P", str(ROOT / "render.py"), "--", "--video", video, "--scale", str(scale),
                        "--samples", "8", "--keep-going", "--out", str(out), "--at", *[f"{t:.3f}" for t in ats]],
                       capture_output=True, text=True)
    fails = [l for l in (r.stdout + r.stderr).splitlines() if "[FAIL]" in l or "Error" in l]
    print("\n".join(fails[:20]) or "render ok")
fnt = ImageFont.truetype(str(ROOT / "assets" / "fonts" / "OpenSans-SemiBold.ttf"), 15)
fntb = ImageFont.truetype(str(ROOT / "assets" / "fonts" / "OpenSans-Bold.ttf"), 16)
tw, th = int(1920 * scale), int(1080 * scale)
cols, per = 5, 40
cap_h = 62
for sheet_i in range(0, len(spans), per):
    chunk = list(enumerate(spans))[sheet_i:sheet_i + per]
    rows = (len(chunk) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (tw + 10) + 10, rows * (th + cap_h + 10) + 10), "#2b2b2b")
    d = ImageDraw.Draw(sheet)
    for k, (i, (n, a, b)) in enumerate(chunk):
        x = 10 + (k % cols) * (tw + 10)
        y = 10 + (k // cols) * (th + cap_h + 10)
        f = out / f"{int(round(ats[i] * FPS)):06d}.png"
        if f.exists():
            sheet.paste(Image.open(f).convert("RGB").resize((tw, th)), (x, y))
        said = " ".join(w["word"] for w in words if a - 0.05 <= w["start"] < b - 0.05)
        m, s = divmod(a, 60)
        d.rectangle([x, y + th, x + tw, y + th + cap_h], fill="#fffaf0")
        d.text((x + 6, y + th + 2), f"#{i + 1}  {int(m)}:{s:04.1f}", font=fntb, fill="#c43a3a")
        lines = textwrap.wrap(said, 62)[:2]
        for j, ln in enumerate(lines):
            d.text((x + 6, y + th + 21 + j * 19), ln, font=fnt, fill="#222222")
    p = ROOT / "out" / f"storyboard_{video}_{sheet_i // per + 1}.jpg"
    sheet.save(p, quality=88)
    print("wrote", p.name, sheet.size)
