"""Backgrounds (each fills 1920x1080 unless noted).  Call them first in a shot (they sit at the back).
Most take parent/x/y/s so they can be zoomed or panned by animating the returned group."""
from .core import *
import random

INK = "#111111"
SAND, SAND_D, SAND_L = "#e8d2b4", "#d3b893", "#f2e3cc"
RUIN, RUIN_LINE, RUIN_D = "#f5e3c8", "#d9bf9c", "#b9946c"


def white(parent=None):
    return shape(rect(-200, -200, 2320, 1480), "#ffffff", None, 0, parent)


def solid(color, parent=None):
    return shape(rect(-400, -400, 2720, 1880), color, None, 0, parent)


def vgrad(c1, c2, parent=None, y1=0, y2=1080, x=-400, w=2720, y=-400, h=1880):
    return shape(rect(x, y, w, h), Grad([(0, c1), (1, c2)], (0, y1), (0, y2)), None, 0, parent)


def seaweed(parent, x, y, h, color, w=34, sway=40, seed=1, alpha=1.0, leaves=True):
    """one tall wavy strand with leaf blobs (kelp)"""
    rnd = random.Random(seed)
    g = group(parent, x, y)
    pts = [(0, 0)]
    n = 6
    for i in range(1, n + 1):
        pts.append((math.sin(i * 1.3 + seed) * sway * (i / n), -h * i / n))
    stroke(smooth(pts, closed=False), color, w * 0.35, g, alpha=alpha)
    if leaves:
        for i in range(1, n + 1):
            px, py = pts[i]
            sd = 1 if i % 2 else -1
            lw, lh = w * 0.9, h / n * 0.95
            shape(smooth([(px, py + lh * 0.3), (px + sd * lw * 0.9, py - lh * 0.2), (px + sd * lw * 0.3, py - lh * 0.75),
                          (px, py - lh * 0.4)]), color, None, 0, g, alpha=alpha)
            shape(smooth([(px, py + lh * 0.2), (px - sd * lw * 0.7, py - lh * 0.1), (px - sd * lw * 0.3, py - lh * 0.6),
                          (px, py - lh * 0.3)]), color, None, 0, g, alpha=alpha)
    return g


def kelp_clump(parent, x, y, count=7, spread=260, h=(320, 560), seed=3, palette=None, alpha=1.0):
    rnd = random.Random(seed)
    pal = palette or ["#1f8a7e", "#2aa58c", "#3cbf9a", "#177369", "#5a9b86"]
    for i in range(count):
        seaweed(parent, x + rnd.uniform(-spread / 2, spread / 2), y + rnd.uniform(-20, 20), rnd.uniform(*h),
                rnd.choice(pal), w=rnd.uniform(36, 52), sway=rnd.uniform(15, 40), seed=seed * 10 + i, alpha=alpha)


def branch_coral(parent, x, y, s=1.0, color="#f08aa8"):
    g = group(parent, x, y, s=s)
    for a, l in ((-60, 90), (-30, 120), (0, 100), (30, 110), (60, 80)):
        ex, ey = math.sin(math.radians(a)) * l, -math.cos(math.radians(a)) * l
        stroke(smooth([(0, 0), (ex * 0.5, ey * 0.6), (ex, ey)], closed=False), color, 14, g)
        stroke(line((ex * 0.6, ey * 0.65), (ex * 0.6 + (15 if a >= 0 else -15), ey * 0.65 - 30)), color, 10, g)
    return g


def tube_coral(parent, x, y, s=1.0, color="#e3a0d8"):
    g = group(parent, x, y, s=s)
    for dx, h in ((-40, 110), (-12, 160), (18, 130), (46, 90)):
        shape(rrect(dx - 14, -h, 28, h + 10, 14), color, None, 0, g)
        shape(ellipse(dx, -h + 4, 10, 5), "#c77fbd", None, 0, g)
    return g


def starfish(parent, x, y, r=40, color="#f2a0a0", rot=0):
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36 - 90)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(a) * rr, y + math.sin(a) * rr))
    return shape(smooth(pts, t=0.5), color, None, 0, parent)


def bricks(parent, x, y, s=1.0, color=RUIN_LINE):
    g = group(parent, x, y, s=s)
    for seg in (((0, 0), (40, 0)), ((40, 0), (40, 14)), ((20, 14), (70, 14)), ((-10, 28), (30, 28)), ((30, 14), (30, 28))):
        stroke(line(*seg), color, 4, g)
    return g


def ruins_underwater(parent=None, x=0, y=0, s=1.0, dim=False):
    """The 'arena': blue water gradient, kelp, stepped sandstone ruins left & right, sand floor."""
    g = group(parent, x, y, s=s, name="bg_ruins")
    vgrad("#6fb3f6", "#1d84ef", g, 0, 900)
    # far pale rocks in the middle
    for (cx, cy, rx, ry) in ((1380, 900, 90, 50), (1450, 910, 70, 40), (560, 905, 80, 40)):
        shape(ellipse(cx, cy, rx, ry), "#6f9cc4", None, 0, g, alpha=0.8)
    kelp_clump(g, 900, 940, 6, 500, (120, 260), seed=9, palette=["#3a8fc0", "#4aa0c8", "#3584b5"], alpha=0.8)
    # back kelp
    kelp_clump(g, 130, 700, 8, 300, (350, 620), seed=4)
    kelp_clump(g, 1780, 700, 8, 300, (330, 600), seed=7)
    # left ruins
    L = poly([(-60, 600), (120, 600), (130, 640), (210, 645), (220, 700), (330, 705), (340, 760), (520, 770),
              (530, 820), (700, 840), (760, 900), (830, 930), (-60, 1000)])
    shape(L, RUIN, RUIN_LINE, 5, g)
    shape(poly([(-60, 700), (300, 730), (600, 800), (820, 920), (-60, 980)]), "#f0dcbf", None, 0, g)
    for (a, b) in (((0, 690), (330, 712)), ((0, 790), (560, 800)), ((40, 870), (700, 880))):
        stroke(line(a, b), RUIN_LINE, 5, g)
    shape(rect(440, 830, 110, 70), RUIN_D, RUIN_LINE, 5, g)
    shape(rect(470, 865, 80, 35), "#a07c58", None, 0, g)
    bricks(g, 50, 735); bricks(g, 260, 800, 0.8); bricks(g, 600, 880, 0.7)
    # right ruins
    R = poly([(1980, 590), (1900, 600), (1880, 650), (1760, 660), (1740, 720), (1600, 730), (1590, 790), (1450, 800),
              (1430, 850), (1260, 880), (1200, 930), (1980, 1000)])
    shape(R, RUIN, RUIN_LINE, 5, g)
    shape(poly([(1980, 720), (1650, 760), (1400, 850), (1220, 925), (1980, 980)]), "#f0dcbf", None, 0, g)
    for (a, b) in (((1920, 700), (1600, 735)), ((1920, 810), (1420, 830)), ((1900, 880), (1300, 905))):
        stroke(line(a, b), RUIN_LINE, 5, g)
    shape(rect(1480, 860, 110, 60), RUIN_D, RUIN_LINE, 5, g)
    shape(rect(1760, 840, 120, 80), RUIN_D, RUIN_LINE, 5, g)
    bricks(g, 1700, 770); bricks(g, 1350, 880, 0.8)
    # arch at far right
    shape(path("M1850,700 A60,70 0 0 1 1970,700 L1970,600 L1850,600 Z"), RUIN, RUIN_LINE, 5, g)
    shape(path("M1870,705 A45,55 0 0 1 1960,705 L1960,760 L1870,760 Z"), "#5aa8e8", None, 0, g)
    # sand floor
    shape(smooth([(-100, 930), (500, 905), (960, 925), (1500, 905), (2020, 930), (2020, 1200), (-100, 1200)]),
          SAND, None, 0, g)
    shape(smooth([(-100, 990), (700, 975), (1300, 985), (2020, 975), (2020, 1200), (-100, 1200)]), "#e3cba9", None, 0, g)
    # coral & starfish
    branch_coral(g, 600, 830, 0.9)
    tube_coral(g, 60, 960, 1.0)
    tube_coral(g, 1860, 800, 0.6, "#e7a3d4")
    starfish(g, 1880, 800, 36, rot=12)
    if dim:
        shape(rect(-100, -100, 2120, 1280), "#000022", None, 0, g, alpha=0.25)
    return g


def burrow_dark(parent=None, x=0, y=0, s=1.0, gray=False):
    """night-dark water + sand mound bottom + thin vertical line (the 'burrow' / mantis-vision scenes)"""
    g = group(parent, x, y, s=s, name="bg_burrow")
    vgrad("#1b2433", "#243246", g, 0, 1080)
    stroke(line((610, -100), (610, 900)), "#8a93a3", 5, g)
    shape(smooth([(-100, 860), (300, 820), (700, 850), (1000, 800), (1400, 840), (2020, 800), (2020, 1200), (-100, 1200)]),
          "#f6dcc0", None, 0, g)
    return g


def sea_surface(parent=None, x=0, y=0, s=1.0, horizon=430, sky="#ffffff"):
    """flat side view: white sky, light-blue sea with little white wave dashes"""
    g = group(parent, x, y, s=s, name="bg_sea")
    shape(rect(-200, -400, 2320, horizon + 400), sky, None, 0, g)
    shape(rect(-200, horizon, 2320, 1200), "#86bdf7", None, 0, g)
    rnd = random.Random(5)
    for i in range(46):
        xx, yy = rnd.uniform(-100, 2000), rnd.uniform(horizon + 40, 1060)
        l = rnd.uniform(40, 110)
        stroke(smooth([(xx, yy), (xx + l * 0.5, yy - 4), (xx + l, yy)], closed=False), "#ffffff", 5, g, alpha=0.9)
    return g


def planks_topdown(parent=None, x=0, y=0, s=1.0, color="#a67c52", line_c="#8e6438", vanish=(960, -1600)):
    """wooden deck seen from above with converging plank lines"""
    g = group(parent, x, y, s=s, name="bg_planks")
    shape(rect(-300, -300, 2520, 1680), color, None, 0, g)
    for i in range(-8, 9):
        bx = 960 + i * 330
        stroke(line((vanish[0] + i * 70, vanish[1]), (bx, 1400)), line_c, 16, g)
    return g


def sand_topdown(parent=None, x=0, y=0, s=1.0, color="#f8dcc0"):
    g = group(parent, x, y, s=s, name="bg_sandtop")
    shape(rect(-300, -300, 2520, 1680), color, None, 0, g)
    rnd = random.Random(2)
    for i in range(120):
        shape(circle(rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(1.5, 3)), "#e9c9a6", None, 0, g, alpha=0.7)
    return g


def beach_rocks(parent=None, x=0, y=0, s=1.0):
    """front-facing beach: blue sky, brown jagged cliffs, flat sand"""
    g = group(parent, x, y, s=s, name="bg_beach")
    vgrad("#6aaef5", "#1e87ef", g, 0, 600)
    cliff = "#7a5c45"
    shape(poly([(-100, 760), (-100, 240), (40, 190), (120, 260), (170, 230), (300, 330), (360, 300), (430, 520),
                (520, 560), (600, 760)]), cliff, None, 0, g)
    shape(poly([(1250, 760), (1300, 460), (1400, 380), (1480, 300), (1560, 330), (1640, 220), (1760, 260), (1850, 180),
                (2020, 230), (2020, 760)]), cliff, None, 0, g)
    for pts in (((150, 300), (190, 560)), ((330, 380), (360, 600)), ((1500, 360), (1470, 640)), ((1720, 300), (1700, 600)),
                ((1880, 260), (1900, 520))):
        stroke(line(*pts), "#5f4535", 14, g)
    shape(poly([(400, 760), (560, 520), (700, 560), (820, 760)]), "#6b4f3b", None, 0, g)
    shape(poly([(1100, 760), (1220, 560), (1330, 600), (1420, 760)]), "#6b4f3b", None, 0, g)
    shape(smooth([(-100, 700), (500, 690), (1000, 710), (1500, 690), (2020, 700), (2020, 1200), (-100, 1200)]), "#f2cfa6", None, 0, g)
    stroke(smooth([(-100, 760), (600, 745), (1400, 760), (2020, 745)], closed=False), "#e6bf93", 10, g)
    stroke(smooth([(300, 1035), (420, 1025), (560, 1040)], closed=False), "#e6bf93", 8, g)
    return g


def shoreline(parent=None, x=0, y=0, s=1.0):
    """high-angle beach: blue water bottom-left, sand right, distant dunes"""
    g = group(parent, x, y, s=s, name="bg_shore")
    shape(rect(-200, -200, 2320, 1500), "#ffffff", None, 0, g)
    shape(smooth([(-200, 360), (300, 330), (700, 300), (1100, 330), (1500, 270), (2120, 250), (2120, 1300), (-200, 1300)]),
          "#e4b98d", None, 0, g)
    shape(smooth([(-200, 380), (600, 360), (1100, 370), (1600, 330), (2120, 300), (2120, 1300), (-200, 1300)]),
          "#f5d1a8", None, 0, g)
    water = smooth([(-200, 395), (500, 385), (1000, 395), (1240, 420), (1180, 520), (1020, 640), (880, 820),
                    (820, 1000), (760, 1300), (-200, 1300)])
    shape(water, "#409bf2", None, 0, g)
    stroke(smooth([(1250, 420), (1180, 530), (1030, 650), (890, 830), (830, 1010), (770, 1300)], closed=False),
           "#e8c39c", 22, g)
    return g


def deep_blue(parent=None):
    return vgrad("#4a6b8e", "#173d7a", parent, 0, 1080)


def sand_card(parent=None):
    """sandy texture card (for 'CRUSTACEAN LORE')"""
    g = group(parent, name="bg_sandcard")
    shape(rect(-200, -200, 2320, 1480), "#f1dcbd", None, 0, g)
    rnd = random.Random(11)
    for i in range(16):
        y0 = rnd.uniform(-100, 1100)
        pts = [(-200, y0)]
        for k in range(1, 9):
            pts.append((-200 + k * 300, y0 + rnd.uniform(-70, 70)))
        shape(smooth(pts + [(2200, y0 + 90), (-200, y0 + 90)], t=0.8), rnd.choice(["#ead1ad", "#f6e5ca", "#e5c9a1"]),
              None, 0, g, alpha=0.8)
    return g
