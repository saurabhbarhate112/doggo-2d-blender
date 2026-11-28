"""Render one mid-shot frame per shot and tile them.
usage: python tools/contact.py VIDEO [scale] [frac] [tmin] [tmax]"""
import subprocess, sys, os, importlib, re, pathlib
from PIL import Image, ImageDraw
ROOT = pathlib.Path(__file__).resolve().parents[1]
video = sys.argv[1]; scale = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
frac = float(sys.argv[3]) if len(sys.argv) > 3 else 0.6
src = (ROOT / "videos" / video / "shots.py").read_text(encoding="utf8")
if "CUES = [" in src:
    cues = [float(t) for t in re.findall(r'\("\w+", ([\d.]+)\)', src[src.index("CUES = ["):])]
    end = float(re.search(r"END = ([\d.]+)", src).group(1))
    times = list(zip(cues, cues[1:] + [end]))
else:
    block = src[src.index("SHOTS = ["):]
    times = [(float(a), float(b)) for a, b in re.findall(r"\(\s*([\d.]+),\s*([\d.]+),", block)]
tmin = float(sys.argv[4]) if len(sys.argv) > 4 else -1
tmax = float(sys.argv[5]) if len(sys.argv) > 5 else 1e9
times = [(a, b) for a, b in times if tmin <= a < tmax]
ats = [a + (b - a) * frac for a, b in times]
out = ROOT / "out" / f"contact_{video}"
out.mkdir(parents=True, exist_ok=True)
B = r"C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
r = subprocess.run([B, "-b", "--factory-startup", "-P", str(ROOT / "render.py"), "--", "--video", video, "--scale", str(scale),
                    "--samples", "6", "--keep-going", "--out", str(out), "--at", *[f"{t:.3f}" for t in ats]], capture_output=True, text=True)
err = [l for l in (r.stdout + r.stderr).splitlines() if "Error" in l or "Traceback" in l or "File \"" in l or l.startswith("[shot]") is False and "rror" in l]
print("\n".join((r.stdout + r.stderr).splitlines()[-25:]) if r.returncode or err else "ok")
FPS = 24000 / 1001
tw, th = int(1920 * scale), int(1080 * scale)
cols = 6
rows = (len(ats) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th), "gray")
for i, t in enumerate(ats):
    f = out / f"{int(round(t * FPS)):06d}.png"
    if f.exists():
        im = Image.open(f).convert("RGB").resize((tw, th))
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 70, 16], fill="black"); d.text((2, 2), f"{i} {t:.1f}", fill="yellow")
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(ROOT / "out" / f"contact_{video}{'_' + sys.argv[4] if len(sys.argv) > 4 else ''}.jpg", quality=85)
print("sheet", sheet.size)
