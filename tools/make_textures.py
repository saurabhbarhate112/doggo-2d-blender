"""Procedural overlay textures (no AI): paper fibre, chalk dust/erasure, riso grain, halftone.  RGBA 1920x1080 PNGs."""
import pathlib
import numpy as np
from PIL import Image, ImageFilter

OUT = pathlib.Path(__file__).resolve().parents[1] / "assets" / "textures"
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1920, 1080
rng = np.random.default_rng(7)


def blur(a, r):
    im = Image.fromarray(np.uint8(np.clip(a, 0, 1) * 255))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r))) / 255.0


def save(name, rgb, alpha):
    a = np.uint8(np.clip(alpha, 0, 1) * 255)
    img = np.dstack([np.broadcast_to(np.uint8(rgb), (H, W, 3)) if np.ndim(rgb) == 1 else np.uint8(rgb), a])
    Image.fromarray(img, "RGBA").save(OUT / name)
    print("wrote", name)


# paper fibre: soft blotches + fine fibres, warm brown
n1 = blur(rng.random((H, W)), 6)
n2 = rng.random((H, W))
fib = np.zeros((H, W))
for _ in range(2500):
    x, y = rng.integers(0, W), rng.integers(0, H)
    L = rng.integers(8, 40)
    ang = rng.uniform(0, np.pi)
    for t in range(L):
        xx, yy = int(x + np.cos(ang) * t), int(y + np.sin(ang) * t)
        if 0 <= xx < W and 0 <= yy < H:
            fib[yy, xx] = 1
fib = blur(fib, 0.6)
save("paper.png", np.array([110, 80, 50]), (n1 - 0.45) * 0.9 + (n2 > 0.985) * 0.25 + fib * 0.22)

# chalk: slate-coloured speckles that break up lines (erasure) + white dust smudges
sp = (rng.random((H, W)) > 0.72).astype(float)
sp = blur(sp, 0.7)
save("chalk_holes.png", np.array([44, 50, 56]), sp * 0.85)
dust = blur(rng.random((H, W)), 18)
save("chalk_dust.png", np.array([235, 235, 228]), np.clip((dust - 0.5) * 1.6, 0, 1) * 0.18 + (rng.random((H, W)) > 0.995) * 0.35)

# riso grain: fine dark + light specks
g = rng.random((H, W))
save("riso_grain.png", np.array([30, 30, 60]), (g > 0.93) * 0.22 + blur(rng.random((H, W)), 1.2) * 0.0)
save("riso_light.png", np.array([250, 246, 236]), (rng.random((H, W)) > 0.9) * 0.35)

# halftone dots (for skies / shading)
yy, xx = np.mgrid[0:H, 0:W]
cell = 18
cx, cy = (xx % cell) - cell / 2, (yy % cell) - cell / 2
r = 2.5 + 4.5 * (yy / H)
save("halftone.png", np.array([255, 72, 176]), (np.hypot(cx, cy) < r).astype(float) * 0.55)
