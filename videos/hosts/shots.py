"""Protagonist concept sheets (one still per candidate + a line-up).  Render with:
blender -b --factory-startup -P render.py -- --video hosts --at 0.5 1.5 2.5 3.5 4.5 5.5 --out out/hosts"""
import math
import random
from doggo.core import *
from doggo.hosts import Caveman, Jester, Explorer, Rock, Skeleton, tube, blob, bell
from doggo import bgs

INK = "#111111"
EXPR = [("smug", dict(eyes="half", brows="smug", mouth="smirk")),
        ("shocked", dict(eyes="shock", brows="raised", mouth="shout")),
        ("laughing", dict(eyes="laugh", brows="raised", mouth="laugh")),
        ("crying", dict(eyes="cry", brows="worried", mouth="wobble"))]
CARD = (60, 226, 1040, 1044)


def header(letter, name, tag, accent):
    shape(circle(118, 112, 58), accent, INK, 9)
    text(letter, 118, 108, 86, FONT_TITLE, "#ffffff", INK, 7)
    text(name, 200, 92, 92, FONT_TITLE, INK, align="LEFT")
    text(tag, 202, 168, 44, FONT_HAND, "#4a4a4a", align="LEFT")


def card_frame():
    x0, y0, x1, y1 = CARD
    shape(rrect(x0, y0, x1 - x0, y1 - y0, 34), None, INK, 9)


def busts(cls, kw, hx, hy, sb, col, dy=0):
    cs = [(1286, 432), (1664, 432), (1286, 832), (1664, 832)]
    r = 168
    for (cx, cy), (lab, ex) in zip(cs, EXPR):
        shape(circle(cx, cy, r), col, None, 0)
        with clipping(("circle", cx, cy, r - 2)):
            args = dict(kw)
            args.update(ex)
            cls(None, cx - sb * hx, cy - sb * hy + dy, sb, **args)
        shape(circle(cx, cy, r), None, INK, 9)
        text(lab, cx, cy + r + 32, 44, FONT_HAND, INK)


# ------------------------------------------------------------------ scene cards
def cave_card():
    x0, y0, x1, y1 = CARD
    with clipping(("rect", x0, y0, x1, y1)):
        shape(rect(x0, y0, x1 - x0, y1 - y0), Grad([(0, "#f1cf9f"), (1, "#dcae78")], (0, y0), (0, y1)), None, 0)
        # cave mouth (dark arch) with rocky rim
        shape(smooth([(120, 1044), (130, 700), (220, 470), (420, 360), (640, 350), (850, 440), (960, 640), (990, 1044)]),
              "#5b3b26", None, 0)
        shape(smooth([(190, 1044), (200, 730), (280, 530), (450, 430), (630, 425), (800, 500), (900, 680), (920, 1044)]),
              "#3a2418", None, 0)
        # ochre cave paintings on the rock face
        P = "#c0502e"
        for (hx, hy, rot) in ((110, 380, -10), (175, 315, 12), (980, 330, 8)):
            g = group(None, hx, hy, rot=rot)
            shape(ellipse(0, 0, 22, 26), P, None, 0, g, alpha=0.85)
            for k, (fx, fy) in enumerate(((-24, -30), (-10, -44), (4, -46), (18, -40), (30, -12))):
                stroke(line((fx * 0.4, fy * 0.3), (fx, fy)), P, 11, g, alpha=0.85)
        mg = group(None, 900, 280, s=0.8)
        stroke(smooth([(-70, 0), (-60, -40), (0, -55), (60, -40), (70, 0)], closed=False), P, 9, mg, alpha=0.85)
        stroke(line((-70, 0), (70, 0)), P, 9, mg, alpha=0.85)
        stroke(smooth([(70, -30), (100, -10), (104, 30), (90, 40)], closed=False), P, 9, mg, alpha=0.85)
        for lx in (-55, -25, 30, 58):
            stroke(line((lx, 0), (lx, 40)), P, 9, mg, alpha=0.85)
        stroke(smooth([(80, -5), (110, 5), (125, -5)], closed=False), "#f6efe0", 6, mg)
        for k, sx in enumerate((-150, -100)):
            stroke(line((sx, -40), (sx, 20)), P, 8, mg, alpha=0.85)
            shape(circle(sx, -52, 9), P, None, 0, mg, alpha=0.85)
            stroke(line((sx - 20, -60), (sx + 30, -10)), P, 6, mg, alpha=0.85)
        # ground
        shape(smooth([(x0 - 20, 930), (300, 915), (650, 925), (x1 + 20, 912), (x1 + 20, y1 + 10), (x0 - 20, y1 + 10)]),
              "#b98653", None, 0)
        stroke(smooth([(x0 - 20, 930), (300, 915), (650, 925), (x1 + 20, 912)], closed=False), INK, 8)
        for (px_, py_, r_) in ((150, 975, 26), (205, 990, 16), (1000, 960, 30)):
            shape(blob(px_, py_, r_, seed=px_), "#9a9aa2", INK, 6)
        # campfire
        fg = group(None, 900, 965)
        tube([(-70, 10), (70, -18)], "#8b5a2b", 22, fg, lw=6)
        tube([(-70, -18), (70, 10)], "#7a4a22", 22, fg, lw=6)
        shape(smooth([(-55, -10), (-62, -80), (-28, -120), (-18, -170, "k"), (8, -122), (30, -150, "k"), (52, -90),
                      (55, -10)]), "#ff8a1e", INK, 7, fg)
        shape(smooth([(-30, -12), (-30, -60), (-6, -98, "k"), (14, -60), (32, -84, "k"), (32, -12)]), "#ffd23a", None, 0, fg)
        for (sx, sy) in ((-40, -210), (20, -240), (55, -200)):
            shape(circle(sx, sy, 5), "#ffb02e", None, 0, fg)
    card_frame()


def castle_card():
    x0, y0, x1, y1 = CARD
    with clipping(("rect", x0, y0, x1, y1)):
        shape(rect(x0, y0, x1 - x0, y1 - y0), "#d9d2e6", None, 0)
        for row in range(10):
            yy = y0 + 30 + row * 66
            stroke(line((x0, yy), (x1, yy)), "#b9afcf", 5)
            for col in range(9):
                xx = x0 + (col * 120) + (60 if row % 2 else 0)
                stroke(line((xx, yy), (xx, yy + 66)), "#b9afcf", 5)
        # arched window with sky
        shape(path("M760,640 L760,430 A90,90 0 0 1 940,430 L940,640 Z"), "#a8dcff", INK, 9)
        shape(circle(890, 420, 28), "#ffffff", None, 0, alpha=0.9)
        shape(circle(860, 430, 22), "#ffffff", None, 0, alpha=0.9)
        stroke(line((850, 340), (850, 640)), INK, 8)
        stroke(line((760, 500), (940, 500)), INK, 8)
        # royal banner with crown
        shape(poly([(150, y0 - 10), (330, y0 - 10), (330, 640), (240, 590), (150, 640)]), "#d6303e", INK, 9)
        stroke(line((150, 300), (330, 300)), "#ffc52e", 10)
        shape(poly([(190, 470), (190, 400), (215, 430), (240, 380), (265, 430), (290, 400), (290, 470)]), "#ffc52e", INK, 7)
        # floor
        shape(rect(x0, 900, x1 - x0, 200), "#b49b78", None, 0)
        for k in range(12):
            stroke(line((x0 + k * 110 - 200, y1 + 20), (x0 + k * 90, 900)), "#9c845f", 5)
        stroke(line((x0, 900), (x1, 900)), INK, 8)
    card_frame()


def portal_card():
    x0, y0, x1, y1 = CARD
    with clipping(("rect", x0, y0, x1, y1)):
        shape(rect(x0, y0, x1 - x0, y1 - y0), "#14204a", None, 0)
        cols = ["#2b4cb8", "#3f73e6", "#5fa8ff", "#8fd0ff", "#c4ecff"]
        for k in range(14):
            r = 620 - k * 42
            shape(ellipse(550, 560, r, r * 0.9, rot=k * 17), cols[k % 5], None, 0, alpha=0.55)
        import math as _m
        for arm in range(4):
            pts = []
            th = 0.0
            while True:
                r = 30 * _m.exp(0.26 * th)
                if r > 640:
                    break
                a_ = th + arm * _m.pi / 2
                pts.append((550 + _m.cos(a_) * r, 560 + _m.sin(a_) * r * 0.9))
                th += 0.25
            n = len(pts)
            stroke(smooth(pts, closed=False), "#ffffff", 16, None, alpha=0.32,
                   widths=[0.2 + 1.6 * i / max(1, n - 1) for i in range(n)])
        shape(circle(550, 560, 60), "#ffffff", None, 0, alpha=0.8)
        rnd = random.Random(4)
        for k in range(28):
            shape(circle(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(2, 5)), "#ffffff", None, 0, alpha=0.8)
        for (cx, cy, s_, lab) in ((180, 360, 1.0, "10,000 BC"), (900, 330, 0.9, "3000 BC"), (930, 760, 0.8, "1347 AD")):
            g = group(None, cx, cy, s=s_)
            shape(circle(0, 0, 44), "#fff4d6", INK, 7, g)
            stroke(line((0, 0), (0, -28)), INK, 6, g)
            stroke(line((0, 0), (20, 8)), INK, 6, g)
            text(lab, 0, 76, 40, FONT_HAND, "#ffffff", parent=g)
        shape(ellipse(550, 1000, 230, 38), "#7fe3ff", None, 0, alpha=0.6)
        shape(ellipse(550, 1000, 170, 26), "#ffffff", None, 0, alpha=0.7)
    card_frame()


def meadow_card():
    x0, y0, x1, y1 = CARD
    with clipping(("rect", x0, y0, x1, y1)):
        shape(rect(x0, y0, x1 - x0, y1 - y0), Grad([(0, "#9ad8ff"), (1, "#dff4ff")], (0, y0), (0, 800)), None, 0)
        shape(circle(890, 340, 62), "#ffe066", None, 0)
        for (cx, cy, s_) in ((230, 330, 1.0), (640, 290, 0.8)):
            g = group(None, cx, cy, s=s_)
            for (bx, by_, br) in ((-60, 10, 42), (-10, -18, 56), (50, 6, 44), (0, 22, 40)):
                shape(circle(bx, by_, br), "#ffffff", None, 0, g)
        # stone circle on the far hill (it has watched that get built too)
        shape(smooth([(x0 - 20, 720), (300, 650), (620, 690), (x1 + 20, 640), (x1 + 20, 900), (x0 - 20, 900)]),
              "#a6dc7f", None, 0)
        for k in range(5):
            sx = 150 + k * 46
            shape(rect(sx, 642 + (k % 2) * 5, 28, 54), "#9da1ad", INK, 4)
        shape(rect(144, 630, 124, 16), "#9da1ad", INK, 4)
        shape(rect(282, 628, 76, 16), "#9da1ad", INK, 4)
        shape(smooth([(x0 - 20, 860), (350, 830), (700, 850), (x1 + 20, 820), (x1 + 20, y1 + 10), (x0 - 20, y1 + 10)]),
              "#86c95e", None, 0)
        stroke(smooth([(x0 - 20, 860), (350, 830), (700, 850), (x1 + 20, 820)], closed=False), INK, 8)
        rnd = random.Random(9)
        for k in range(16):
            gx, gy = rnd.uniform(x0 + 20, x1 - 20), rnd.uniform(880, 1030)
            for d in (-12, 0, 12):
                stroke(line((gx, gy), (gx + d, gy - 26)), "#4f9a2f", 6)
        for (px_, py_, r_) in ((180, 990, 22), (950, 1000, 26), (990, 975, 14)):
            shape(blob(px_, py_, r_, seed=px_), "#a5a9b5", INK, 6)
            shape(circle(px_ - r_ * 0.25, py_ - r_ * 0.1, 2.5), INK, None, 0)
            shape(circle(px_ + r_ * 0.2, py_ - r_ * 0.1, 2.5), INK, None, 0)
    card_frame()


def museum_card():
    x0, y0, x1, y1 = CARD
    with clipping(("rect", x0, y0, x1, y1)):
        shape(rect(x0, y0, x1 - x0, y1 - y0), "#efe3cc", None, 0)
        shape(rect(x0, 820, x1 - x0, 260), "#c4a983", None, 0)
        stroke(line((x0, 820), (x1, 820)), INK, 7)
        shape(rect(x0, 980, x1 - x0, 80), "#8f7653", None, 0)
        # framed cave painting
        shape(rect(130, 330, 230, 180), "#c99a2e", INK, 8)
        shape(rect(150, 350, 190, 140), "#f1d9b0", None, 0)
        stroke(smooth([(190, 450), (200, 400), (250, 385), (300, 400), (305, 450)], closed=False), "#b8432c", 8)
        for lx in (205, 230, 270, 295):
            stroke(line((lx, 450), (lx, 475)), "#b8432c", 7)
        # spotlight
        shape(poly([(500, y0 - 10), (600, y0 - 10), (820, 900), (280, 900)]), "#fff6c4", None, 0, alpha=0.55)
        # plinth + plaque
        shape(rect(330, 900, 440, 150), "#ffffff", INK, 9)
        shape(rect(325, 888, 450, 26), "#ffffff", INK, 8)
        shape(rrect(440, 945, 220, 56, 8), "#d8b65a", INK, 6)
        text("GARY  c. 10,000 BC", 550, 973, 26, FONT_SANS, INK)
        # velvet rope
        for sx in (150, 950):
            shape(rect(sx - 10, 760, 20, 220), "#d8b65a", INK, 6)
            shape(circle(sx, 752, 18), "#d8b65a", INK, 6)
        stroke(smooth([(150, 772), (230, 840), (300, 852)], closed=False), "#b3202f", 16)
        stroke(smooth([(950, 772), (870, 840), (800, 852)], closed=False), "#b3202f", 16)
        # sign
        sg = group(None, 900, 420, rot=4)
        shape(rrect(-110, -50, 220, 100, 10), "#ffffff", INK, 7, sg)
        text("PLEASE DO", 0, -14, 30, FONT_SANS, "#b3202f", parent=sg)
        text("NOT TOUCH", 0, 22, 30, FONT_SANS, "#b3202f", parent=sg)
    card_frame()


# ------------------------------------------------------------------ sheets
def s_grug():
    bgs.white()
    header("A", "GRUG  the caveman", "Lives in the past. Smells like it. Explains everything first-hand.", "#f2a33a")
    cave_card()
    Caveman(None, 520, 1000, 0.7)
    busts(Caveman, dict(arms="rest"), 0, -700, 0.47, "#ffe2b8", dy=10)


def s_jinx():
    bgs.white()
    header("B", "JINX  the court jester", "Has outlived 14 kings. Roasted every single one of them.", "#7a3fd2")
    castle_card()
    Jester(None, 560, 990, 0.64)
    busts(Jester, dict(arms="rest"), 0, -800, 0.37, "#e7dcff", dy=10)


def s_stix():
    bgs.white()
    header("C", "STIX  the time traveller", "A stickman explorer. Visits the past so you don't have to.", "#e8302a")
    portal_card()
    e = Explorer(None, 550, 1000, 0.68)
    e.add_magnifier()
    busts(Explorer, dict(arms="rest"), 0, -790, 0.56, "#d9ecff", dy=18)


def s_rocky():
    bgs.white()
    header("D", "ROCKY  the rock", "Has watched humans for 300,000 years. Deeply unimpressed.", "#8f939f")
    meadow_card()
    Rock(None, 520, 1000, 0.8)
    busts(Rock, dict(arms="rest"), 0, -470, 0.44, "#e4f5d6", dy=18)


def s_gary():
    bgs.white()
    header("E", "GARY  the ancient human", "Museum exhibit #47. Died around 10,000 BC. Still has opinions.", "#d8b65a")
    museum_card()
    Skeleton(None, 550, 894, 0.72)
    busts(Skeleton, dict(arms="rest"), 0, -680, 0.6, "#f6ecd6", dy=14)


def s_lineup():
    bgs.white()
    text("Pick the host!", 960, 96, 104, FONT_TITLE, "#ffffff", INK, 9)
    feet = 880
    Caveman(None, 250, feet, 0.56, flip=True)
    Jester(None, 640, feet, 0.52, arms="rest")
    e = Explorer(None, 990, feet, 0.6)
    e.add_magnifier()
    Rock(None, 1350, feet, 0.62, arms="rest")
    Skeleton(None, 1730, feet, 0.66)
    stroke(line((60, feet + 6), (1860, feet + 6)), "#dddddd", 6)
    for x_, l_, n_ in ((250, "A", "GRUG"), (640, "B", "JINX"), (990, "C", "STIX"), (1350, "D", "ROCKY"), (1730, "E", "GARY")):
        text(f"{l_}  {n_}", x_, feet + 80, 70, FONT_TITLE, INK)


SHOTS = [(0, 1, s_grug), (1, 2, s_jinx), (2, 3, s_stix), (3, 4, s_rocky), (4, 5, s_gary), (5, 6, s_lineup)]
