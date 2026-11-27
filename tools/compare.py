"""side-by-side + overlay of a render against a reference image.  usage: compare.py render.png ref.png out.png [w h]"""
import sys
from PIL import Image
r = Image.open(sys.argv[1]).convert("RGB"); f = Image.open(sys.argv[2]).convert("RGB")
w, h = f.size
r = r.crop((0, 0, w, h))
ov = Image.blend(r, f, 0.5)
out = Image.new("RGB", (w * 3, h), "white")
out.paste(r, (0, 0)); out.paste(f, (w, 0)); out.paste(ov, (2 * w, 0))
s = 1500 / out.width
out.resize((int(out.width * s), int(out.height * s))).save(sys.argv[3])
