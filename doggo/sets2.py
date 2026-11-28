"""Layered hero sets for the v2 videos (richer than tpsets): foreground in near-black ink, background layers in
soft coloured outlines (atmospheric depth).  Every set is built into a parent group so a shot can frame it by
scaling/offsetting that group (outline widths are normalised, see core.LWNORM).
Full-frame design space: 1920 x 1080, ground line ~860 unless noted."""
import math
import random
from .core import *
from .hosts import blob

INK = "#111111"
WHITE = "#ffffff"


def _rnd(seed):
    return random.Random(seed)


def full(parent, col):
    return shape(rect(-600, -600, 3120, 2280), col, None, 0, parent)


# ================================================================== bathroom
def bathroom2(parent=None, lamp=True, cabinet=True, seed=3):
    g = group(parent, name="bathroom2")
    full(g, "#cdeee6")
    shape(rect(-600, -600, 3120, 1460), Grad([(0, "#e3f7f2"), (1, "#bfe6dc")], (0, -200), (0, 860)), None, 0, g)
    for x in range(-600, 2600, 116):
        stroke(line((x, -600), (x, 846)), "#a6d4c8", 4, g)
    for y in range(-520, 846, 116):
        stroke(line((-600, y), (2600, y)), "#a6d4c8", 4, g)
    r = _rnd(seed)
    for _ in range(26):
        cx, cy = -600 + 116 * r.randint(0, 27) + 30, -520 + 116 * r.randint(0, 11) + 26
        stroke(line((cx, cy), (cx + 26, cy)), WHITE, 6, g, alpha=0.8)
    shape(rect(-600, 400, 3120, 56), "#63b8a6", None, 0, g)
    stroke(line((-600, 400), (2600, 400)), "#3e8f7e", 5, g)
    stroke(line((-600, 456), (2600, 456)), "#3e8f7e", 5, g)
    for x in range(-600, 2600, 58):
        shape(poly([(x, 428), (x + 29, 408), (x + 58, 428), (x + 29, 448)]), "#86cdbd", None, 0, g)
    # window + light beam
    shape(poly([(40, 330), (300, 330), (860, 860), (-300, 860)]), "#fffbe0", None, 0, g, alpha=0.22)
    shape(rrect(0, 60, 320, 290, 18), WHITE, INK, 10, g)
    shape(rrect(24, 84, 272, 242, 8), Grad([(0, "#dff4ff"), (1, "#a8d8f5")], (0, 84), (0, 326)), INK, 6, g)
    stroke(line((160, 84), (160, 326)), WHITE, 12, g)
    stroke(line((24, 205), (296, 205)), WHITE, 12, g)
    for k in range(9):
        shape(circle(50 + (k * 61) % 240, 110 + (k * 47) % 200, 9 + k % 3 * 4), WHITE, None, 0, g, alpha=0.45)
    # floor
    shape(rect(-600, 860, 3120, 900), "#ece6da", None, 0, g)
    for row in range(5):
        y0 = 860 + row * 66
        for col in range(-6, 30):
            if (row + col) % 2 == 0:
                shape(rect(col * 116 - (row % 2) * 0, y0, 116, 66), "#d8cfbf", None, 0, g)
    shape(rect(-600, 836, 3120, 30), "#fbfaf6", INK, 7, g)
    # towel ring
    shape(circle(1560, 470, 34), None, "#c9ced6", 10, g)
    shape(circle(1560, 440, 12), "#c9ced6", INK, 4, g)
    shape(smooth([(1500, 500, "k"), (1620, 500, "k"), (1630, 700), (1612, 730, "k"), (1508, 730, "k"), (1490, 700)]),
          "#ff8fb1", INK, 8, g)
    for yy in (650, 680):
        stroke(line((1494, yy), (1626, yy)), WHITE, 9, g)
    # framed duck picture
    shape(rrect(1700, 160, 210, 170, 10), "#e0a526", INK, 8, g)
    shape(rect(1722, 182, 166, 126), "#bfe8ff", INK, 5, g)
    shape(ellipse(1800, 272, 46, 30), "#ffd23a", INK, 5, g)
    shape(circle(1838, 236, 22), "#ffd23a", INK, 5, g)
    shape(poly([(1856, 236), (1880, 242), (1856, 248)]), "#ff8a1e", INK, 3, g)
    shape(circle(1842, 230, 4), INK, None, 0, g)
    # trash can + bath mat
    shape(smooth([(1650, 1010, "k"), (1790, 1010, "k"), (1776, 860, "k"), (1664, 860, "k")]), "#c9ced6", INK, 9, g)
    shape(rrect(1650, 846, 140, 26, 10), "#aab2bd", INK, 8, g)
    for xx in (1690, 1720, 1750):
        stroke(line((xx, 885), (xx - 2, 990)), "#aab2bd", 5, g)
    shape(ellipse(900, 1030, 300, 46), "#7ec3f0", INK, 8, g)
    if cabinet:
        shape(rrect(420, 290, 250, 300, 14), WHITE, INK, 10, g)
        shape(rrect(438, 308, 214, 264, 8), Grad([(0, "#eaf7ff"), (1, "#bcdff3")], (0, 308), (0, 572)), INK, 6, g)
        stroke(line((470, 340), (520, 390)), WHITE, 10, g)
        shape(circle(632, 440, 9), "#c9ced6", INK, 4, g)
    if lamp:
        stroke(line((900, -600), (900, 60)), INK, 6, g)
        shape(smooth([(820, 140, "k"), (980, 140, "k"), (940, 60, "k"), (860, 60, "k")]), "#ffd23a", INK, 9, g)
        shape(ellipse(900, 144, 40, 12), "#fff6c8", INK, 6, g)
    return g


# ================================================================== Stone Age snowscape
def _range(parent, pts, fill, line_col, w=5, cap=None):
    shape(smooth(pts), fill, line_col, w, parent)


def pine2(parent, x, y, s=1.0, col="#2f7a4a", ink=INK, lw=8, snow=True):
    g = group(parent, x, y, s=s)
    shape(rect(-12, -70, 24, 70), "#7a4721", ink, lw * 0.8, g)
    for k in range(3):
        yy = -60 - k * 85
        w_ = 140 - k * 34
        shape(poly([(-w_, yy), (-w_ * 0.4, yy - 40), (-w_ * 0.6, yy - 46), (0, yy - 150), (w_ * 0.6, yy - 46),
                    (w_ * 0.4, yy - 40), (w_, yy)]), col, ink, lw, g)
        if snow:
            shape(smooth([(-w_ * 0.45, yy - 80), (0, yy - 150, "k"), (w_ * 0.45, yy - 80), (w_ * 0.18, yy - 68),
                          (0, yy - 84), (-w_ * 0.18, yy - 66)]), WHITE, None, 0, g)
    return g


def mammoth_sil(parent, x, y, s=1.0, col="#a9bccf", flip=False):
    g = group(parent, x, y, s=(-s if flip else s, s))
    shape(smooth([(-120, 0, "k"), (-120, -60), (-150, -110), (-100, -170), (0, -190), (70, -170), (110, -130),
                  (140, -60), (160, 0, "k"), (120, 0, "k"), (110, -40), (60, -50), (40, 0, "k"), (0, 0, "k"), (-10, -40),
                  (-70, -40), (-80, 0, "k")]), col, None, 0, g)
    stroke(smooth([(130, -80), (180, -40), (200, -70)], closed=False), col, 26, g)
    stroke(smooth([(120, -100), (190, -60), (220, -110)], closed=False), "#f4f8fb", 10, g)
    return g


def snowscape(parent=None, cave=True, mammoths=True, fire=True, seed=7):
    g = group(parent, name="snowscape")
    shape(rect(-600, -600, 3120, 1500), Grad([(0, "#86c3ee"), (0.75, "#d8eefa"), (1, "#eef8fd")], (0, -300), (0, 760)),
          None, 0, g)
    shape(circle(1620, 150, 150), "#fff6c8", None, 0, g, alpha=0.25)
    shape(circle(1620, 150, 70), "#fff9dc", None, 0, g)
    for (cx, cy, s_) in ((300, 120, 1.0), (1150, 80, 0.8), (1900, 230, 0.7)):
        for (dx, dy, r) in ((0, 0, 60), (60, 10, 46), (-56, 14, 42), (24, -30, 44)):
            shape(circle(cx + dx * s_, cy + dy * s_, r * s_), WHITE, None, 0, g, alpha=0.9)
    # far mountains
    far = [(-600, 700), (-400, 430), (-260, 520), (-80, 330, "k"), (120, 500), (300, 420), (520, 250, "k"), (760, 470),
           (980, 380), (1200, 200, "k"), (1420, 420), (1600, 330, "k"), (1800, 470), (2000, 300, "k"), (2250, 480),
           (2500, 380), (2600, 700)]
    shape(smooth(far + [(2600, 900), (-600, 900)]), "#bfd3e8", "#97b0ca", 5, g)
    for (px, py) in ((-80, 330), (520, 250), (1200, 200), (1600, 330), (2000, 300)):
        shape(smooth([(px - 70, py + 70), (px, py, "k"), (px + 80, py + 76), (px + 40, py + 60), (px + 12, py + 82),
                      (px - 20, py + 58)]), "#f4f9fd", None, 0, g)
    # mid hills
    shape(smooth([(-600, 760), (-200, 640), (300, 690), (800, 610), (1300, 680), (1800, 600), (2300, 680), (2600, 650),
                  (2600, 1000), (-600, 1000)]), "#e6f0f8", "#a7bdd2", 5, g)
    r = _rnd(seed)
    for k in range(16):
        x = r.uniform(700, 2500)
        if 1300 < x < 1500:
            continue
        pine2(g, x, r.uniform(650, 700), r.uniform(0.32, 0.5), col="#78a3a6", ink="#7f9db3", lw=4)
    if mammoths:
        mammoth_sil(g, 1380, 690, 0.55)
        mammoth_sil(g, 1520, 700, 0.42)
    # ground
    shape(smooth([(-600, 870), (0, 850), (600, 866), (1200, 846), (1900, 862), (2600, 850), (2600, 1800), (-600, 1800)]),
          Grad([(0, "#fbfdff"), (1, "#dbe8f3")], (0, 850), (0, 1200)), INK, 8, g)
    for k in range(14):
        x = r.uniform(-400, 2400)
        y = r.uniform(900, 1060)
        stroke(smooth([(x - 60, y), (x, y - 8), (x + 60, y)], closed=False), "#cddff0", 7, g)
    for k in range(8):
        x = 980 + k * 70
        shape(ellipse(x, 940 + (k % 2) * 26, 14, 8), "#cfe0ef", None, 0, g)
    if cave:
        cliff = [(-600, 880), (-600, 120), (-300, 60), (-60, 130), (180, 110), (420, 190), (620, 300), (760, 520),
                 (800, 700), (830, 880)]
        shape(smooth(cliff), Grad([(0, "#a3a5b4"), (1, "#7d7f90")], (0, 100), (0, 880)), INK, 10, g)
        for (a, b) in (((-500, 300), (-200, 280)), ((60, 250), (360, 300)), ((520, 420), (700, 470)),
                       ((-560, 520), (-380, 560)), ((600, 640), (760, 700))):
            stroke(smooth([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 14), b], closed=False), "#66687a", 7, g)
        shape(smooth([(-600, 140), (-300, 50), (-60, 118), (180, 96), (420, 176), (600, 280), (560, 300), (420, 228),
                      (300, 220), (180, 150), (40, 180), (-80, 160), (-300, 110), (-600, 200)]), WHITE, INK, 8, g)
        shape(smooth([(170, 880, "k"), (150, 640), (220, 470), (380, 420), (540, 470), (610, 640), (590, 880, "k")]),
              "#2a1f2b", INK, 10, g)
        if fire:
            shape(ellipse(380, 840, 190, 60), "#ff9a3c", None, 0, g, alpha=0.35)
            shape(circle(380, 760, 170), Grad([(0, "#ffb347", 0.55), (1, "#ffb347", 0.0)], (380, 760), radial=True, r=170),
                  None, 0, g)
        for k in range(7):
            x = 230 + k * 52
            shape(poly([(x - 14, 440 + (k % 2) * 10), (x + 14, 440 + (k % 2) * 10), (x, 500 + (k % 3) * 18)]),
                  "#d8f1ff", INK, 4, g)
        # drifts + rocks in front of the cliff
        shape(smooth([(-600, 900), (-300, 820), (60, 860), (160, 900), (-600, 960)]), WHITE, INK, 8, g)
        shape(blob(700, 880, 60, seed=4, n=8, jit=0.15), "#9a9cab", INK, 8, g)
        shape(smooth([(630, 860), (700, 836), (770, 860), (700, 850)]), WHITE, None, 0, g)
    return g


def campfire(parent, x, y, s=1.0):
    """logs + two flame frames (returns (group, flame_a, flame_b)) - flicker with flicker()"""
    g = group(parent, x, y, s=s)
    for a in (-18, 18):
        gg = group(g, 0, 0, rot=a)
        shape(rrect(-90, -18, 180, 36, 16), "#8a5a33", INK, 7, gg)
        shape(ellipse(88, 0, 12, 16), "#d9a46a", INK, 5, gg)
    fa = group(g, 0, -10)
    shape(smooth([(-60, 0), (-70, -70), (-30, -110), (-20, -170, "k"), (10, -100), (40, -150, "k"), (66, -60), (56, 0)]),
          "#ff7a1e", INK, 7, fa)
    shape(smooth([(-30, 0), (-34, -50), (-6, -90, "k"), (14, -50), (30, -76, "k"), (36, -20), (26, 0)]), "#ffd23a", None, 0, fa)
    fb = group(g, 0, -10)
    shape(smooth([(-62, 0), (-60, -80), (-36, -130, "k"), (-10, -90), (20, -180, "k"), (50, -90), (64, -40), (56, 0)]),
          "#ff7a1e", INK, 7, fb)
    shape(smooth([(-32, 0), (-28, -60), (-12, -96, "k"), (8, -56), (22, -110, "k"), (34, -30), (26, 0)]), "#ffd23a", None, 0, fb)
    return g, fa, fb


def flicker(a, b, f0, f1, every=4):
    sw = switch("a")
    sw.add("a", a)
    sw.add("b", b)
    k = 0
    for f in range(int(f0), int(f1), every):
        sw.at(f, "a" if k % 2 == 0 else "b")
        k += 1
    return sw


def snowfall(parent, f0, f1, n=46, every=3, seed=9, area=(-100, -200, 2020, 1100), r=(5, 11), speed=150, alpha=0.95):
    """drifting flakes; keys every `every` frames (choppy, cheap to render)"""
    rnd = _rnd(seed)
    x0, y0, x1, y1 = area
    for i in range(n):
        fl = shape(circle(0, 0, rnd.uniform(*r)), WHITE, None, 0, parent, alpha=alpha)
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        sp = speed * rnd.uniform(0.7, 1.3)
        ph = rnd.uniform(0, 6.28)
        for f in range(int(f0), int(f1) + every, every):
            t = (f - f0) / FPS
            yy = y0 + ((y - y0) + sp * t) % (y1 - y0)
            key(fl, f, x + 26 * math.sin(ph + t * 2.1), yy, ease="const")
    return parent


# ================================================================== simple stages
def white_stage(parent=None, floor_y=980, shadow_x=960, shadow_w=360):
    g = group(parent, name="white")
    full(g, WHITE)
    shape(ellipse(shadow_x, floor_y, shadow_w, 34), "#000000", None, 0, g, alpha=0.08)
    return g


def burst_bg(parent=None, c1="#ffe066", c2="#ff9a3c", cx=960, cy=540, n=18, rot=0):
    g = group(parent, name="burstbg")
    full(g, c2)
    for k in range(n):
        a0 = math.radians(rot + k * 360 / n)
        a1 = math.radians(rot + (k + 0.5) * 360 / n)
        shape(poly([(cx, cy), (cx + math.cos(a0) * 2400, cy + math.sin(a0) * 2400),
                    (cx + math.cos(a1) * 2400, cy + math.sin(a1) * 2400)]), c1, None, 0, g)
    shape(circle(cx, cy, 900), Grad([(0, "#ffffff", 0.35), (1, "#ffffff", 0.0)], (cx, cy), radial=True, r=900), None, 0, g)
    return g


def cave_wall(parent=None, seed=5):
    g = group(parent, name="cavewall")
    shape(rect(-600, -600, 3120, 2280), Grad([(0, "#c79a6b"), (1, "#8f6a47")], (0, 0), (0, 1080)), None, 0, g)
    r = _rnd(seed)
    for k in range(9):
        cx, cy = r.uniform(0, 1920), r.uniform(0, 860)
        shape(blob(cx, cy, r.uniform(80, 160), seed=k + seed, n=7, jit=0.3), "#b88a5c", None, 0, g, alpha=0.6)
    for k in range(7):
        x, y = r.uniform(0, 1900), r.uniform(0, 840)
        stroke(smooth([(x, y), (x + 40, y + 30), (x + 30, y + 80), (x + 70, y + 120)], closed=False), "#6f4f33", 6, g)
    for (hx, hy, rot) in ((260, 230, -10), (1600, 180, 14), (1460, 300, -6)):
        hg = group(g, hx, hy, rot=rot)
        shape(ellipse(0, 20, 34, 40), "#b8432f", None, 0, hg, alpha=0.8)
        for k, a in enumerate((-50, -25, 0, 25)):
            stroke(line((math.sin(math.radians(a)) * 20, 0), (math.sin(math.radians(a)) * 64, -50 + abs(a) * 0.5)),
                   "#b8432f", 16, hg, alpha=0.8)
        stroke(line((-30, 20), (-66, 0)), "#b8432f", 15, hg, alpha=0.8)
    shape(rect(-600, 860, 3120, 900), "#7d5a3b", INK, 8, g)
    return g


def marble_wall(parent=None):
    g = group(parent, name="marblewall")
    full(g, "#f3ead8")
    for row in range(8):
        y = row * 120
        off = 0 if row % 2 == 0 else 130
        for x in range(-600 + off, 2600, 260):
            shape(rect(x, y, 260, 120), "#f6efe1", "#d8c9aa", 5, g)
    for k in range(6):
        x = 140 + k * 330
        stroke(smooth([(x, 40), (x + 60, 160), (x + 30, 260), (x + 90, 400)], closed=False), "#d6c7a6", 4, g)
    for cx in (220, 1700):
        shape(rect(cx - 80, 0, 160, 860), "#fbf7ee", INK, 8, g)
        for k in range(-60, 70, 30):
            stroke(line((cx + k, 30), (cx + k, 830)), "#e2d6bf", 6, g)
        shape(rrect(cx - 110, -10, 220, 50, 10), "#fbf7ee", INK, 8, g)
    shape(rect(-600, 860, 3120, 900), "#c8b28e", INK, 8, g)
    for x in range(-600, 2600, 200):
        stroke(line((x, 860), (x - 120, 1100)), "#b49c76", 5, g)
    return g


def castle_wall(parent=None):
    g = group(parent, name="castlewall")
    full(g, "#9a9aa3")
    for row in range(9):
        y = row * 100
        off = 0 if row % 2 == 0 else 90
        for x in range(-600 + off, 2600, 180):
            shape(rrect(x + 4, y + 4, 172, 92, 10), "#a9a9b2", "#76767f", 5, g)
    for (tx, ty) in ((330, 330), (1620, 330)):
        shape(rrect(tx - 16, ty, 32, 130, 6), "#7a4721", INK, 6, g)
        shape(smooth([(tx - 30, ty), (tx + 30, ty), (tx + 22, ty - 70), (tx, ty - 120, "k"), (tx - 22, ty - 70)]),
              "#ff9a3c", INK, 6, g)
        shape(circle(tx, ty - 40, 120), Grad([(0, "#ffd27a", 0.45), (1, "#ffd27a", 0.0)], (tx, ty - 40), radial=True, r=120),
              None, 0, g)
    shape(poly([(860, 60), (1060, 60), (1060, 420), (960, 360), (860, 420)]), "#c0392b", INK, 8, g)
    shape(circle(960, 200, 50), "#ffd23a", INK, 6, g)
    shape(rect(-600, 860, 3120, 900), "#6d6d76", INK, 8, g)
    return g


def sky_portal(parent, x, y, s=1.0):
    """swirl hole in the sky (returns group; spin it)"""
    g = group(parent, x, y, s=s)
    for k, (r, c) in enumerate(((150, "#3a2a7a"), (115, "#6a4fd6"), (80, "#9f8cff"), (45, "#e4ddff"))):
        shape(circle(0, 0, r), c, INK if k == 0 else None, 9 if k == 0 else 0, g)
    for k in range(5):
        a = k * 72
        pts = [(math.cos(math.radians(a + j * 24)) * (20 + j * 26), math.sin(math.radians(a + j * 24)) * (20 + j * 26))
               for j in range(6)]
        stroke(smooth(pts, closed=False), WHITE, 7, g, alpha=0.8)
    return g


# ================================================================== chapter card (reference "CRUSTACEAN LORE" style)
def _cave_painting(g, kind, x, y, s, col="#9c3b22", alpha=0.55):
    p = group(g, x, y, s=s)
    if kind == "mammoth":
        shape(smooth([(-120, 0, "k"), (-130, -70), (-90, -140), (10, -160), (90, -130), (130, -60), (150, 10, "k"), (110, 10, "k"),
                      (100, -30), (60, -40), (40, 10, "k"), (0, 10, "k"), (-10, -30), (-70, -30), (-80, 10, "k")]), col, None, 0, p,
              alpha=alpha)
        stroke(smooth([(130, -70), (180, -20), (200, -60)], closed=False), col, 22, p, alpha=alpha)
    elif kind == "hunter":
        shape(circle(0, -150, 22), col, None, 0, p, alpha=alpha)
        for a, b in (((0, -128), (0, -50)), ((0, -50), (-30, 0)), ((0, -50), (30, 0)), ((0, -110), (-40, -70)),
                     ((0, -110), (50, -120))):
            stroke(line(a, b), col, 14, p, alpha=alpha)
        stroke(line((-20, -60), (120, -190)), col, 9, p, alpha=alpha)
    elif kind == "deer":
        shape(smooth([(-80, -40), (-60, -80), (40, -86), (80, -60), (70, -30), (-60, -26)]), col, None, 0, p, alpha=alpha)
        for xx in (-60, -30, 40, 60):
            stroke(line((xx, -40), (xx + 4, 20)), col, 10, p, alpha=alpha)
        stroke(line((70, -70), (100, -120)), col, 12, p, alpha=alpha)
        shape(circle(104, -126, 18), col, None, 0, p, alpha=alpha)
        for sd in (-1, 1):
            stroke(smooth([(100, -140), (100 + sd * 20, -180), (100 + sd * 40, -200)], closed=False), col, 7, p, alpha=alpha)
    elif kind == "hand":
        shape(ellipse(0, 20, 34, 40), col, None, 0, p, alpha=alpha)
        for a in (-44, -16, 10, 34):
            stroke(line((math.sin(math.radians(a)) * 20, 0), (math.sin(math.radians(a)) * 64, -54 + abs(a) * 0.4)), col, 16, p,
                   alpha=alpha)
        stroke(line((-30, 20), (-70, 0)), col, 15, p, alpha=alpha)
    return p


def painted(parent, txt, x, y, size, fill="#8a4a24", hi="#f2c98a", fnt=FONT_TITLE, fat=0.04):
    """big chunky letters 'painted' on rock: a lighter rim above, a dark edge below, the paint on top (embossed).
    A same-colour outline fattens the letters into a rounded heavy look."""
    g = group(parent, x, y)
    ow = size * fat
    text(txt, -3, -4, size, fnt, hi, hi, ow, parent=g, alpha=0.95)
    text(txt, 3, 5, size, fnt, "#5a2c14", "#5a2c14", ow, parent=g, alpha=0.35)
    text(txt, 0, 0, size, fnt, fill, fill, ow, parent=g)
    return g


def era_card(parent=None, top="LEVEL 1", main="THE STONE AGE", sub="20,000 years ago", seed=4):
    """full-bleed cave-wall card; returns (group, [top, main, sub]) - pop the words on the beats"""
    g = group(parent, name="eracard")
    full(g, "#d9b48a")
    r = _rnd(seed)
    bands = [(0, "#e6c49a"), (180, "#d8b081"), (360, "#e2bd8f"), (560, "#cfa476"), (760, "#dcb486"), (930, "#c99c6e")]
    for i, (y0, c) in enumerate(bands):
        pts = [(-600, y0 + 60)]
        for k in range(9):
            pts.append((-400 + k * 320, y0 + r.uniform(-50, 50)))
        pts += [(2600, y0 + 40), (2600, 1800), (-600, 1800)]
        shape(smooth(pts), c, None, 0, g)
    for k in range(260):
        shape(circle(r.uniform(0, 1920), r.uniform(0, 1080), r.uniform(2, 5)), r.choice(["#b88a5c", "#f0d6b0", "#a87a50"]), None, 0,
              g, alpha=0.6)
    for k in range(6):
        x0, y0 = r.uniform(100, 1800), r.uniform(80, 1000)
        stroke(smooth([(x0, y0), (x0 + 30, y0 + 40), (x0 + 10, y0 + 90)], closed=False), "#a07448", 5, g, alpha=0.7)
    _cave_painting(g, "mammoth", 250, 960, 1.0)
    _cave_painting(g, "hunter", 520, 990, 0.9)
    _cave_painting(g, "deer", 1600, 960, 1.1)
    _cave_painting(g, "hunter", 1380, 990, 0.8)
    for (hx, hy, rr) in ((180, 180, -12), (1760, 150, 14), (1660, 300, -8)):
        hp = _cave_painting(g, "hand", hx, hy, 1.0, "#b8432f", 0.7)
        hp.rotation_euler.z = -math.radians(rr)
    w1 = painted(g, top, 960, 250, 130, "#7a3b22")
    w2 = painted(g, main, 960, 480, 250, "#8a4a24")
    w3 = painted(g, sub, 960, 690, 84, "#6b3a1e", fnt=FONT_HAND, fat=0.02)
    return g, [w1, w2, w3]
