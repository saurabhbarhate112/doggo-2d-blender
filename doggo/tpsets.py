"""Backgrounds ('sets') and recurring UI for the toilet-paper history video.  Sets fill 1920x1080 (call first)."""
import math
import random
from .core import *
from .hosts import tube, blob, INK, WHITE
from . import ancient as A

SKY = ("#8fd3ff", "#e3f5ff")


def _sky(parent, c1="#8fd3ff", c2="#e3f5ff", y2=800):
    return shape(rect(-300, -300, 2520, 1680), Grad([(0, c1), (1, c2)], (0, 0), (0, y2)), None, 0, parent)


def clouds(parent=None, pts=((300, 200, 1.0), (1500, 150, 0.8), (1000, 260, 0.6)), alpha=1.0):
    for (cx, cy, s_) in pts:
        g = group(parent, cx, cy, s=s_)
        for (bx, by, br) in ((-70, 10, 50), (-15, -22, 66), (52, 6, 52), (0, 26, 48)):
            shape(circle(bx, by, br), WHITE, None, 0, g, alpha=alpha)


def ground(parent, y, col, line_col=INK, wav=14, seed=1):
    rnd = random.Random(seed)
    pts = [(-300, y)] + [(x, y + rnd.uniform(-wav, wav)) for x in range(0, 2200, 300)] + [(2300, y)]
    shape(smooth(pts + [(2300, 1500, "k"), (-300, 1500, "k")]), col, None, 0, parent)
    stroke(smooth(pts, closed=False), line_col, 8, parent)


# ---------------------------------------------------------------- modern
def bathroom(parent=None, dark=False):
    g = group(parent)
    wall = "#c9ecec" if not dark else "#7aa0a8"
    shape(rect(-300, -300, 2520, 1300), wall, None, 0, g)
    for k in range(-2, 22):
        stroke(line((k * 110, -300), (k * 110, 760)), mix(wall, INK, 0.12), 5, g)
    for k in range(-2, 10):
        stroke(line((-300, k * 110), (2300, k * 110)), mix(wall, INK, 0.12), 5, g)
    shape(rect(-300, 760, 2520, 40), mix(wall, INK, 0.25), INK, 8, g)
    shape(rect(-300, 800, 2520, 700), "#e9e2d2" if not dark else "#9a9384", None, 0, g)
    for k in range(-2, 24):
        stroke(line((k * 120, 800), (k * 120 - 300, 1200)), mix("#e9e2d2", INK, 0.1), 5, g)
    stroke(line((-300, 800), (2300, 800)), INK, 8, g)
    # little plant + towel ring for life
    shape(rrect(1640, 640, 120, 120, 16), "#e98c5a", INK, 8, g)
    for k, (dx, h) in enumerate(((-30, 160), (0, 200), (30, 150), (-50, 110), (50, 120))):
        stroke(smooth([(1700, 640), (1700 + dx * 1.5, 640 - h * 0.6), (1700 + dx * 2.6, 640 - h)], closed=False), "#4fae3a", 14, g)
    shape(circle(250, 300, 60), None, "#c9ced6", 14, g)
    shape(rect(200, 330, 100, 170), "#ff9aa8", INK, 7, g)
    return g


def vortex(parent=None, cx=960, cy=540, dark="#14204a", scale=1.0):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1680), dark, None, 0, g)
    cols = ["#2b4cb8", "#3f73e6", "#5fa8ff", "#8fd0ff", "#c4ecff"]
    for k in range(16):
        r = (1100 - k * 64) * scale
        shape(ellipse(cx, cy, r, r * 0.92, rot=k * 17), cols[k % 5], None, 0, g, alpha=0.55)
    for arm in range(5):
        pts, th = [], 0.0
        while True:
            r = 30 * math.exp(0.26 * th) * scale
            if r > 1300 * scale:
                break
            a = th + arm * 2 * math.pi / 5
            pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r * 0.9))
            th += 0.25
        n = len(pts)
        stroke(smooth(pts, closed=False), WHITE, 22, g, alpha=0.3, widths=[0.2 + 1.8 * i / max(1, n - 1) for i in range(n)])
    shape(circle(cx, cy, 90 * scale), WHITE, None, 0, g, alpha=0.85)
    rnd = random.Random(4)
    for k in range(40):
        shape(circle(rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(2, 5)), WHITE, None, 0, g, alpha=0.8)
    return g


# ---------------------------------------------------------------- stone age
def ice_age(parent=None, cave=True, mammoths=True):
    g = group(parent)
    _sky(g, "#a9d8f5", "#eef8ff", 700)
    shape(smooth([(-300, 640), (100, 420), (380, 560), (700, 380), (1000, 560), (1300, 400), (1650, 560), (2000, 430), (2300, 600),
                  (2300, 900, "k"), (-300, 900, "k")]), "#d6e6f2", INK, 7, g)
    for (px_, py_) in ((100, 420), (700, 380), (1300, 400), (2000, 430)):
        shape(poly([(px_ - 90, py_ + 70), (px_, py_), (px_ + 90, py_ + 70), (px_ + 40, py_ + 50), (px_, py_ + 80), (px_ - 40, py_ + 50)]),
              WHITE, None, 0, g)
    if mammoths:
        with mono("#9db4c6"):
            for (mx, my, ms) in ((1250, 640, 0.35), (1420, 655, 0.28)):
                mg = group(g, mx, my, s=ms)
                shape(smooth([(-200, 0), (-210, -200), (-120, -300), (60, -320), (200, -250), (230, -120), (200, 0)]), "#9db4c6", None, 0, mg)
                tube([(220, -180), (280, -60), (250, 20)], "#9db4c6", 40, mg, lw=0)
                for lx in (-160, -80, 60, 140):
                    shape(rect(lx - 26, -40, 52, 100), "#9db4c6", None, 0, mg)
    ground(g, 720, "#f7fbff", seed=3)
    for (tx, ty, ts) in ((1750, 760, 0.9), (1880, 800, 0.7), (60, 780, 0.8)):
        A.pine(g, tx, ty, ts)
    if cave:
        shape(smooth([(-300, 900), (-200, 380), (80, 240), (420, 300), (560, 560), (600, 900)]), "#8a8f9c", INK, 10, g)
        shape(smooth([(60, 900), (80, 620), (200, 500), (330, 520), (420, 660), (440, 900)]), "#2b2420", None, 0, g)
        shape(smooth([(-200, 380), (80, 240), (420, 300), (300, 330), (80, 300), (-100, 400)]), WHITE, None, 0, g)
        shape(circle(260, 780, 120), Grad([(0, "#ffb34a", 0.6), (1, "#ffb34a", 0.0)], (260, 780), radial=True, r=120), None, 0, g)
    for k in range(30):
        rnd = random.Random(k)
        shape(circle(rnd.uniform(0, 1920), rnd.uniform(0, 700), rnd.uniform(3, 7)), WHITE, None, 0, g, alpha=0.9)
    return g


def meadow(parent=None, stream_y=None, flowers=True):
    g = group(parent)
    _sky(g)
    clouds(g)
    shape(smooth([(-300, 640), (300, 540), (900, 600), (1500, 520), (2300, 620), (2300, 900, "k"), (-300, 900, "k")]), "#a6dc7f", None, 0, g)
    ground(g, 700, "#86c95e", seed=5)
    if stream_y:
        A.stream(g, 960, stream_y, 2600, 110)
    rnd = random.Random(9)
    for k in range(18):
        A.grass(g, rnd.uniform(0, 1920), rnd.uniform(760, 1060), rnd.uniform(0.8, 1.3))
    if flowers:
        for k in range(10):
            fx_, fy_ = rnd.uniform(0, 1920), rnd.uniform(780, 1060)
            for j in range(5):
                a = 2 * math.pi * j / 5
                shape(circle(fx_ + math.cos(a) * 12, fy_ + math.sin(a) * 12, 10), rnd.choice(("#ffffff", "#ffd1e8", "#fff2a6")), None, 0, g)
            shape(circle(fx_, fy_, 7), "#ffcf3a", None, 0, g)
    for (tx, ty) in ((150, 700), (1800, 690)):
        stroke(line((tx, ty), (tx, ty - 220)), "#7d5229", 34, g)
        for (bx, by, br) in ((-60, -260, 90), (40, -300, 100), (0, -360, 80), (90, -230, 70), (-90, -200, 60)):
            shape(circle(tx + bx, ty + by, br), "#4fae3a", INK, 8, g)
    return g


def cave_inside(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1680), Grad([(0, "#f1cf9f"), (1, "#d6a670")], (0, 0), (0, 1080)), None, 0, g)
    shape(smooth([(-300, 1100), (-300, 300), (100, 40), (600, -80), (1300, -60), (1900, 60), (2300, 300), (2300, 1100)]), "#c48f5a",
          None, 0, g, alpha=0.35)
    P = "#c0502e"
    for (hx, hy, rot) in ((160, 240, -10), (260, 170, 12), (1760, 220, 8)):
        hg = group(g, hx, hy, rot=rot)
        shape(ellipse(0, 0, 30, 36), P, None, 0, hg, alpha=0.8)
        for (fx_, fy_) in ((-32, -40), (-14, -60), (6, -62), (24, -54), (40, -16)):
            stroke(line((fx_ * 0.4, fy_ * 0.3), (fx_, fy_)), P, 14, hg, alpha=0.8)
    mg = group(g, 1500, 200, s=1.0)
    stroke(smooth([(-90, 0), (-76, -52), (0, -70), (76, -52), (90, 0)], closed=False), P, 11, mg, alpha=0.8)
    stroke(line((-90, 0), (90, 0)), P, 11, mg, alpha=0.8)
    stroke(smooth([(90, -40), (128, -12), (132, 40), (116, 52)], closed=False), P, 11, mg, alpha=0.8)
    for lx in (-70, -32, 38, 74):
        stroke(line((lx, 0), (lx, 52)), P, 11, mg, alpha=0.8)
    ground(g, 900, "#b98653", seed=2)
    return g


# ---------------------------------------------------------------- Greece / Rome
def greece(parent=None, temple=True):
    g = group(parent)
    _sky(g, "#6fc3ff", "#e6f6ff", 700)
    shape(circle(1650, 180, 80), "#ffe066", None, 0, g)
    clouds(g, ((350, 160, 0.9), (1150, 120, 0.7)))
    shape(smooth([(-300, 720), (200, 560), (700, 600), (1200, 520), (1700, 580), (2300, 640), (2300, 900, "k"), (-300, 900, "k")]),
          "#c9d98f", INK, 7, g)
    if temple:
        A.temple(g, 1350, 600, 0.42)
    for (ox, oy) in ((250, 760), (1820, 760)):
        stroke(smooth([(ox, oy), (ox - 10, oy - 120), (ox + 20, oy - 200)], closed=False), "#7d6a52", 26, g)
        for (bx, by, br) in ((-70, -230, 70), (30, -270, 80), (90, -210, 60), (-20, -190, 60)):
            shape(circle(ox + bx, oy + by, br), "#8fae6a", INK, 7, g)
    shape(rect(-300, 760, 2520, 700), "#efe9dc", None, 0, g)
    for k in range(-3, 22):
        stroke(line((k * 140, 760), (k * 140 - 200, 1100)), "#d9d2c3", 5, g)
    stroke(line((-300, 760), (2300, 760)), INK, 8, g)
    return g


def interior(parent=None, wall="#e9c48a", band="#a8452f", floor="#c9a87a", key=True):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1100), wall, None, 0, g)
    shape(rect(-300, 560, 2520, 200), band, None, 0, g)
    if key:
        for k in range(-2, 30):
            x0 = k * 80
            stroke(poly([(x0, 610), (x0 + 40, 610), (x0 + 40, 650), (x0 + 20, 650), (x0 + 20, 630)], closed=False), "#f2dcb0", 7, g)
    shape(rect(-300, 760, 2520, 700), floor, None, 0, g)
    stroke(line((-300, 760), (2300, 760)), INK, 8, g)
    return g


def rome_latrine_room(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), "#e7c99a", None, 0, g)
    for k in range(4):
        cx = 240 + k * 480
        shape(path(f"M{cx-150},560 L{cx-150},260 A150,150 0 0 1 {cx+150},260 L{cx+150},560 Z"), "#c9a273", INK, 8, g)
        shape(path(f"M{cx-110},560 L{cx-110},280 A110,110 0 0 1 {cx+110},280 L{cx+110},560 Z"), "#b8e2ff", None, 0, g)
    shape(rect(-300, 0, 2520, 60), "#b5885a", INK, 8, g)
    for k in range(-2, 30):
        stroke(line((k * 80, 0), (k * 80, 60)), "#9a7048", 5, g)
    shape(rect(-300, 820, 2520, 700), "#d8cdb8", None, 0, g)
    for k in range(-3, 24):
        for j in range(4):
            shape(rect(k * 110 + (55 if j % 2 else 0), 830 + j * 70, 100, 62), "#e4dac6" if (k + j) % 2 else "#cfc3ab", None, 0, g)
    stroke(line((-300, 820), (2300, 820)), INK, 8, g)
    return g


def sewer(parent=None, y0=420):
    """cross-section: room floor line at y0, dark sewer below"""
    g = group(parent)
    shape(rect(-300, y0, 2520, 1200), "#2b2622", None, 0, g)
    for row in range(10):
        yy = y0 + 20 + row * 70
        for c in range(26):
            xx = -300 + c * 100 + (50 if row % 2 else 0)
            shape(rect(xx + 4, yy + 4, 92, 62), "#3a332c" if (c + row) % 3 else "#443b33", None, 0, g)
    shape(path(f"M260,{y0+660} L260,{y0+300} A700,260 0 0 1 1660,{y0+300} L1660,{y0+660} Z"), "#16130f", INK, 8, g)
    shape(rect(260, y0 + 520, 1400, 140), "#4a5a2a", INK, 6, g)
    for k in range(7):
        stroke(smooth([(320 + k * 190, y0 + 560), (380 + k * 190, y0 + 545), (440 + k * 190, y0 + 560)], closed=False), "#6a7a3a", 6, g)
    return g


def rome_city(parent=None):
    g = group(parent)
    _sky(g, "#ffd9a0", "#fff3dc", 700)
    shape(circle(400, 260, 110), "#fff2b0", None, 0, g)
    cg = group(g, 1150, 720)
    shape(path("M-520,0 L-520,-260 A520,120 0 0 1 520,-260 L520,0 Z"), "#e2b98a", INK, 9, cg)
    for row in range(3):
        for k in range(12):
            xx = -470 + k * 85
            yy = -230 + row * 78
            shape(path(f"M{xx},{yy+50} L{xx},{yy+10} A26,26 0 0 1 {xx+52},{yy+10} L{xx+52},{yy+50} Z"), "#7a5a3a", None, 0, cg)
    for (tx, ty) in ((200, 760), (380, 780), (1800, 770)):
        shape(smooth([(tx, ty), (tx - 40, ty - 160), (tx, ty - 330, "k"), (tx + 40, ty - 160)]), "#3f7a3a", INK, 7, g)
    ground(g, 760, "#d9c08a", seed=7)
    return g


def lab(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1100), "#e6f1f7", None, 0, g)
    for k in range(-2, 22):
        stroke(line((k * 120, -300), (k * 120, 760)), "#d4e4ee", 4, g)
    shape(rect(-300, 760, 2520, 700), "#cfd8e0", None, 0, g)
    stroke(line((-300, 760), (2300, 760)), INK, 8, g)
    shape(rect(1350, 200, 420, 300), WHITE, INK, 8, g)
    pts = [(1380, 460), (1460, 400), (1540, 420), (1620, 300), (1700, 260), (1740, 230)]
    stroke(smooth(pts, closed=False), "#e8302a", 10, g)
    for k in range(3):
        fx_ = 180 + k * 120
        shape(path(f"M{fx_-40},560 L{fx_-12},460 L{fx_-12},400 L{fx_+12},400 L{fx_+12},460 L{fx_+40},560 Z"),
              ("#7fd0f5", "#ff9ad0", "#a6e07a")[k], INK, 6, g)
    shape(rect(120, 560, 420, 30), "#9aa3ad", INK, 6, g)
    return g


def theater(parent=None):
    g = group(parent)
    _sky(g, "#6fc3ff", "#e6f6ff", 600)
    for k in range(6):
        r = 1300 - k * 110
        shape(path(f"M{960-r},{900} A{r},{r*0.45} 0 0 1 {960+r},{900} Z"), "#e9e2d2" if k % 2 else "#d9d2c3", INK, 6, g)
    shape(rect(-300, 820, 2520, 700), "#c9a87a", None, 0, g)
    shape(rect(360, 760, 1200, 80), "#b08a5a", INK, 8, g)
    A.mask(g, 200, 240, 0.8, "comedy", -12)
    A.mask(g, 1720, 240, 0.8, "tragedy", 12)
    return g


# ---------------------------------------------------------------- China
def china_palace(parent=None):
    g = group(parent)
    _sky(g, "#ffd3a6", "#fff0dc", 600)
    for (mx, mh) in ((200, 300), (700, 380), (1400, 330), (1900, 360)):
        shape(poly([(mx - 420, 640), (mx, 640 - mh), (mx + 420, 640)]), "#b9c9b0", None, 0, g, alpha=0.8)
    shape(rect(-300, 640, 2520, 900), "#e9d8b8", None, 0, g)
    shape(smooth([(-300, 160), (960, 120), (2300, 160), (2240, 230), (960, 200), (-240, 230)]), "#2f6e4a", INK, 10, g)
    shape(rect(-300, 230, 2520, 40), "#c4302a", INK, 8, g)
    for k in range(6):
        x_ = 80 + k * 352
        shape(rect(x_, 270, 60, 520), "#c4302a", INK, 8, g)
        shape(rect(x_ - 16, 780, 92, 30), "#7a6a5a", INK, 6, g)
    for (lx, ly) in ((420, 360), (1500, 360)):
        stroke(line((lx, 270), (lx, 320)), INK, 5, g)
        shape(ellipse(lx, 370, 44, 54), "#e8302a", INK, 7, g)
        shape(rect(lx - 26, 312, 52, 12), GOLD_(), INK, 4, g)
        shape(rect(lx - 26, 418, 52, 12), GOLD_(), INK, 4, g)
    stroke(line((-300, 810), (2300, 810)), INK, 8, g)
    return g


def GOLD_():
    return "#f2c230"


def desert(parent=None):
    g = group(parent)
    _sky(g, "#ffcf7a", "#fff4da", 700)
    shape(circle(1600, 230, 100), "#fff0a0", None, 0, g)
    shape(smooth([(-300, 700), (300, 560), (800, 650), (1300, 540), (1800, 640), (2300, 560), (2300, 1400, "k"), (-300, 1400, "k")]),
          "#f0c27a", INK, 7, g)
    shape(smooth([(-300, 860), (500, 760), (1100, 850), (1700, 760), (2300, 840), (2300, 1400, "k"), (-300, 1400, "k")]),
          "#e3ad62", INK, 7, g)
    return g


def parchment(parent=None, route=True):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), "#f3e2b8", None, 0, g)
    shape(rect(60, 60, 1800, 960), None, "#b5915a", 14, g)
    rnd = random.Random(3)
    for k in range(30):
        shape(circle(rnd.uniform(80, 1840), rnd.uniform(80, 1000), rnd.uniform(10, 40)), "#e6cf9c", None, 0, g, alpha=0.5)
    for (mx, my) in ((560, 420), (640, 460), (1100, 360), (1180, 400), (1260, 360)):
        shape(poly([(mx - 50, my + 40), (mx, my - 40), (mx + 50, my + 40)]), "#c9a873", INK, 6, g)
    for (dx, dy) in ((800, 620), (900, 640), (1000, 610)):
        stroke(smooth([(dx - 40, dy), (dx, dy - 18), (dx + 40, dy)], closed=False), "#c99a5a", 7, g)
    return g


# ---------------------------------------------------------------- medieval / tudor / farm
def castle_scene(parent=None):
    g = group(parent)
    _sky(g, "#9fd4f7", "#eaf7ff", 600)
    clouds(g, ((300, 160, 0.8), (1600, 120, 0.7)))
    ground(g, 820, "#86c95e", seed=6)
    return g


def stone_room(parent=None, torch=True):
    g = group(parent)
    ST = "#b9b2a3"
    shape(rect(-300, -300, 2520, 1700), ST, None, 0, g)
    for row in range(16):
        yy = -40 + row * 76
        for c in range(20):
            xx = -300 + c * 140 + (70 if row % 2 else 0)
            shape(rrect(xx + 5, yy + 5, 130, 66, 10), mix(ST, "#8f887a", ((c * 7 + row * 5) % 6) / 10), None, 0, g)
    shape(rect(-300, 840, 2520, 600), "#8a7a62", None, 0, g)
    stroke(line((-300, 840), (2300, 840)), INK, 8, g)
    if torch:
        for tx in (220, 1700):
            shape(poly([(tx - 20, 420), (tx + 20, 420), (tx + 10, 520), (tx - 10, 520)]), "#6b4a2f", INK, 6, g)
            A.flame(g, tx, 420, 0.35)
            shape(circle(tx, 380, 160), Grad([(0, "#ffb34a", 0.35), (1, "#ffb34a", 0.0)], (tx, 380), radial=True, r=160), None, 0, g)
    return g


def tudor_room(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), "#7a1f2e", None, 0, g)
    for row in range(8):
        for c in range(14):
            cx, cy = c * 150 + (75 if row % 2 else 0), 60 + row * 110
            shape(smooth([(cx, cy - 30, "k"), (cx + 22, cy), (cx, cy + 30, "k"), (cx - 22, cy)]), "#a8323f", None, 0, g)
    shape(rect(-300, 640, 2520, 160), "#6b4a2f", INK, 8, g)
    for k in range(-2, 22):
        stroke(line((k * 120, 640), (k * 120, 800)), "#4a321f", 6, g)
    shape(rect(-300, 800, 2520, 700), "#5a3d26", None, 0, g)
    stroke(line((-300, 800), (2300, 800)), INK, 8, g)
    return g


def study(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), "#5a4232", None, 0, g)
    for sh in range(4):
        yy = 120 + sh * 170
        shape(rect(1200, yy, 640, 20), "#3a2a1f", INK, 6, g)
        rnd = random.Random(sh)
        x_ = 1210
        while x_ < 1800:
            w_ = rnd.uniform(24, 46)
            h_ = rnd.uniform(100, 145)
            shape(rect(x_, yy - h_, w_, h_), rnd.choice(("#7a2a2a", "#2a4a7a", "#2a6a4a", "#8a6a2a", "#5a2a6a")), INK, 4, g)
            x_ += w_ + 4
    shape(rect(-300, 760, 2520, 700), "#3a2a1f", None, 0, g)
    stroke(line((-300, 760), (2300, 760)), INK, 8, g)
    return g


def farm(parent=None, barn=True):
    g = group(parent)
    _sky(g, "#8fd3ff", "#eef9ff", 700)
    clouds(g, ((260, 180, 0.9), (1400, 140, 0.8)))
    shape(smooth([(-300, 650), (500, 600), (1100, 640), (1700, 590), (2300, 640), (2300, 900, "k"), (-300, 900, "k")]), "#d9c86a", None, 0, g)
    for k in range(14):
        stroke(line((k * 160 - 200, 660), (k * 160 - 400, 900)), "#c9b65a", 6, g)
    if barn:
        bg = group(g, 1560, 660, s=0.6)
        shape(rect(-260, -360, 520, 360), "#c43a3a", INK, 10, bg)
        shape(poly([(-300, -340), (0, -560), (300, -340)]), "#8a2a2a", INK, 10, bg)
        shape(rect(-90, -220, 180, 220), "#f2ead8", INK, 8, bg)
        stroke(line((-90, -220), (90, 0)), "#c43a3a", 12, bg)
        stroke(line((90, -220), (-90, 0)), "#c43a3a", 12, bg)
    ground(g, 780, "#86c95e", seed=8)
    for k in range(10):
        fx_ = -100 + k * 220
        shape(rect(fx_, 700, 20, 120), "#d9b07a", INK, 5, g)
    stroke(line((-200, 730), (2300, 730)), "#d9b07a", 14, g)
    stroke(line((-200, 780), (2300, 780)), "#d9b07a", 14, g)
    return g


def planks(parent=None, col="#b07a45"):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), col, None, 0, g)
    for k in range(-2, 22):
        stroke(line((k * 120, -300), (k * 120, 1400)), mix(col, INK, 0.3), 8, g)
        for j in range(3):
            shape(ellipse(k * 120 + 60, 200 + ((k * 37 + j * 300) % 900), 10, 18), mix(col, INK, 0.2), None, 0, g)
    return g


def sepia(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), "#efe0bd", None, 0, g)
    shape(rect(50, 40, 1820, 1000), None, "#7a5a3a", 14, g)
    shape(rect(80, 70, 1760, 940), None, "#7a5a3a", 5, g)
    for (cx, cy) in ((80, 70), (1840, 70), (80, 1010), (1840, 1010)):
        shape(circle(cx, cy, 26), "#7a5a3a", None, 0, g)
    return g


def space(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), "#101a3c", None, 0, g)
    rnd = random.Random(7)
    for k in range(120):
        shape(circle(rnd.uniform(-100, 2020), rnd.uniform(-100, 1180), rnd.uniform(1.5, 4.5)), WHITE, None, 0, g, alpha=rnd.uniform(0.4, 1))
    return g


def stage(parent=None, spot=True):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1700), "#2a1a2a", None, 0, g)
    for sd in (-1, 1):
        cx = 960 + sd * 900
        shape(smooth([(cx - 260 * sd, -100), (cx + 300 * sd, -100), (cx + 300 * sd, 1200), (cx - 60 * sd, 1200), (cx - 140 * sd, 600),
                      (cx - 260 * sd, 200)]), "#b3202f", INK, 9, g)
        for k in range(4):
            stroke(smooth([(cx - 160 * sd + k * 90 * sd, -100), (cx - 120 * sd + k * 90 * sd, 600), (cx - 20 * sd + k * 90 * sd, 1200)],
                          closed=False), "#8a1a26", 9, g)
    shape(rect(-300, 860, 2520, 600), "#6b4a2f", None, 0, g)
    stroke(line((-300, 860), (2300, 860)), INK, 8, g)
    if spot:
        shape(poly([(860, -100), (1060, -100), (1360, 900), (560, 900)]), "#fff6c4", None, 0, g, alpha=0.25)
        shape(ellipse(960, 900, 400, 60), "#fff6c4", None, 0, g, alpha=0.4)
    return g


def jp_bathroom(parent=None):
    g = group(parent)
    shape(rect(-300, -300, 2520, 1100), "#f4f6f9", None, 0, g)
    for k in range(-2, 22):
        stroke(line((k * 160, -300), (k * 160, 760)), "#e1e6ee", 5, g)
    shape(rect(-300, 760, 2520, 700), "#d6dde6", None, 0, g)
    stroke(line((-300, 760), (2300, 760)), INK, 8, g)
    shape(rrect(1600, 560, 140, 200, 20), "#c9b08a", INK, 7, g)
    for k in range(6):
        stroke(line((1670, 560), (1670 + (k - 2.5) * 30, 400 - (k % 2) * 40)), "#4fae3a", 10, g)
    return g


# ================================================================ UI
def big_text(s, x, y, size=120, fill=WHITE, rot=0, parent=None, ow=None, fnt=FONT_TITLE):
    return text(s, x, y, size, fnt, fill, INK, ow if ow is not None else size * 0.085, parent, rot=rot)


def level_card(n, title, parent=None, y=110):
    """'CHALLENGER 1'-style era title: LEVEL n + era name, white with thick outline"""
    g = group(parent, 960, y)
    text(f"LEVEL {n}", 0, 0, 120, FONT_TITLE, WHITE, INK, 10, g)
    text(title, 0, 104, 100, FONT_TITLE, "#ffe066", INK, 9, g)
    return g


def butt_icon(parent, x, y, s=1.0):
    g = group(parent, x, y, s=s)
    for sd in (-1, 1):
        shape(circle(sd * 30, 0, 40), "#ffb5a0", INK, 7, g)
    stroke(line((0, -30), (0, 30)), INK, 6, g)
    return g


def meter_card(rows, parent=None, x=1500, y=560, s=1.0, title="BUTT-O-METER"):
    """rows: list of (label, value) where value is an int 0..10 (pips) or a short string"""
    g = group(parent, x, y, s=s)
    h = 150 + 92 * len(rows)
    shape(rrect(-330, -h / 2 + 10, 660, h, 34), "#000000", None, 0, g, alpha=0.25)
    shape(rrect(-340, -h / 2, 660, h, 34), "#fff8e8", INK, 10, g)
    shape(rrect(-340, -h / 2, 660, 110, 34), "#ff8a5a", INK, 10, g)
    shape(rect(-332, -h / 2 + 70, 644, 34), "#ff8a5a", None, 0, g)
    butt_icon(g, -250, -h / 2 + 55, 0.7)
    text(title, 30, -h / 2 + 55, 66, FONT_TITLE, WHITE, INK, 6, g)
    for i, (lab, val) in enumerate(rows):
        yy = -h / 2 + 160 + i * 92
        text(lab, -300, yy, 44, FONT_TITLE, INK, parent=g, align="LEFT")
        if isinstance(val, int):
            for k in range(10):
                c = ("#6cc04a" if val >= 7 else "#ffcf3a" if val >= 4 else "#ff5a4a") if k < val else "#e3ddd0"
                shape(rrect(-40 + k * 34, yy - 20, 28, 40, 8), c, INK, 4, g)
            text(f"{val}/10", 300, yy + 40, 30, FONT_SANS, "#7a7a7a", parent=g, align="RIGHT")
        else:
            text(val, -40, yy, 44, FONT_HAND, "#c43a3a", parent=g, align="LEFT")
    return g


def menu_board(items, parent=None, x=960, y=540, s=1.0, title="TODAY'S MENU"):
    """chalkboard menu; items: list of (label, price, icon_fn or None)"""
    g = group(parent, x, y, s=s)
    h = 210 + 120 * len(items)
    shape(rrect(-470, -h / 2, 940, h, 30), "#8a5a32", INK, 12, g)
    shape(rrect(-440, -h / 2 + 30, 880, h - 60, 18), "#2f3a33", INK, 8, g)
    text(title, 0, -h / 2 + 100, 76, FONT_TITLE, "#fff6d6", parent=g)
    rows = []
    for i, (lab, price, icon) in enumerate(items):
        yy = -h / 2 + 210 + i * 120
        rg = group(g, 0, yy)
        if icon:
            icon(rg)
        text(lab, -250, 0, 62, FONT_HAND, "#ffffff", parent=rg, align="LEFT")
        text(price, 380, 0, 52, FONT_HAND, "#ffe066", parent=rg, align="RIGHT")
        stroke(line((40, 20), (250, 20)), "#ffffff", 3, rg, alpha=0.4)
        rows.append(rg)
    return g, rows


def xmark(parent=None, x=0, y=0, r=90, w=26, col="#ff3b3b"):
    g = group(parent, x, y)
    for a, b in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
        stroke(line((a[0] * r, a[1] * r), (b[0] * r, b[1] * r)), INK, w + 14, g)
        stroke(line((a[0] * r, a[1] * r), (b[0] * r, b[1] * r)), col, w, g)
    return g


def check(parent=None, x=0, y=0, r=90, col="#4fc23a"):
    g = group(parent, x, y)
    stroke(poly([(-r, 0), (-r * 0.3, r * 0.7), (r, -r * 0.8)], closed=False), INK, 40, g)
    stroke(poly([(-r, 0), (-r * 0.3, r * 0.7), (r, -r * 0.8)], closed=False), col, 26, g)
    return g


def burst(parent=None, x=0, y=0, txt="!", s=1.0, rot=-6, fill="#ffde1a", tcol=INK, size=110, n=14):
    g = group(parent, x, y, rot=rot, s=s)
    w = max(260, len(txt) * size * 0.62 + 120)
    pts = []
    for k in range(n * 2):
        a = 2 * math.pi * k / (n * 2)
        r = 1.0 if k % 2 == 0 else 0.78
        pts.append((math.cos(a) * w / 2 * r, math.sin(a) * size * 1.25 * r, "k"))
    shape(smooth(pts), fill, INK, 10, g)
    text(txt, 0, 0, size, FONT_TITLE, tcol, parent=g)
    return g


def caption_box(s, parent=None, x=960, y=980, size=56, fill="#fff8e8", tcol=INK):
    g = group(parent, x, y)
    w = len(s) * size * 0.5 + 80
    shape(rrect(-w / 2, -size * 0.85, w, size * 1.7, 22), fill, INK, 8, g)
    text(s, 0, 0, size, FONT_TITLE, tcol, parent=g)
    return g


def label_tag(s, x, y, parent=None, size=48, fill=WHITE, tcol=INK, rot=0):
    g = group(parent, x, y, rot=rot)
    w = len(s) * size * 0.55 + 50
    shape(rrect(-w / 2, -size * 0.75, w, size * 1.5, 16), fill, INK, 7, g)
    text(s, 0, 0, size, FONT_TITLE, tcol, parent=g)
    return g
