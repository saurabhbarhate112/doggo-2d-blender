"""Signature-style candidates: the same Stone Age scene (Grug + "you" + chapter title) in 4 looks.
A) Cave Chalk   B) Paper Museum   C) Sticker Pop   D) Riso Zine"""
import colorsys
import os
from videos.tp2.common import *
from doggo import props2 as P

TEX = os.path.join(ROOT, "assets", "textures")


def overlay(name, alpha=1.0):
    return image(os.path.join(TEX, name), 960, 540, 1920, 1080, alpha=alpha)


def hexrgb(c):
    if not isinstance(c, str):
        return tuple(c[:3])
    h = c.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def rgbhex(r, g, b):
    return "#%02x%02x%02x" % tuple(int(max(0, min(1, v)) * 255) for v in (r, g, b))


def hsv(c):
    return colorsys.rgb_to_hsv(*hexrgb(c))


def cast(parent, sx=760, gx=1420, y=1010, snowball=True):
    """the shared cast: shivering 'you' with a snowball + Grug presenting"""
    Caveman(parent, gx, y, 0.66, arms="hip|present", eyes="happy", brows="raised", mouth="grin", flip=False)
    Stick2(parent, sx, y, 1.45, arms="offer", eyes="pin", mouth="grit")
    if snowball:
        hx, hy = hand("offer")
        A.snowball(parent, sx + hx * 1.45 + 20, y + hy * 1.45, 0.8)


# ================================================================== A) CAVE CHALK
SLATE = "#2b3137"
CHALK = "#f3f0e6"


def chalk_cmap(c):
    h, s, v = hsv(c)
    if s < 0.12 and v > 0.85:
        return "#3b434b"
    return rgbhex(*colorsys.hsv_to_rgb(h, s * 0.8, min(1, 0.45 + v * 0.5)))


def chalk_stroke(c):
    h, s, v = hsv(c)
    return CHALK if v < 0.45 else rgbhex(*colorsys.hsv_to_rgb(h, s * 0.5, 0.95))


CHALK_STYLE = dict(cmap=chalk_cmap, stroke_col=chalk_stroke, jitter=2.4, double=True, fill_alpha=0.96, lw_mul=0.8)


@shot
def a_chalk():
    S2.full(None, SLATE)
    rnd = random.Random(3)
    for k in range(9):
        shape(blob(rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(150, 380), seed=k, n=8, jit=0.3), "#3a4148", None,
              0, alpha=0.5)
    with styled(stroke_col=CHALK, jitter=3.0, double=True, lw_mul=1.0):
        stroke(smooth([(-50, 640), (200, 420), (360, 520), (620, 300), (860, 500), (1060, 380), (1300, 520), (1560, 330),
                       (1800, 480), (1980, 420)], closed=False), CHALK, 7)
        for (px, py) in ((620, 300), (1560, 330)):
            stroke(smooth([(px - 60, py + 60), (px, py + 30), (px + 70, py + 64)], closed=False), CHALK, 5)
        stroke(smooth([(-50, 860), (500, 840), (1100, 866), (1980, 846)], closed=False), CHALK, 8)
        stroke(smooth([(100, 860), (120, 600), (260, 470), (420, 500), (540, 640), (560, 860)], closed=False), CHALK, 9)
    for k in range(9):
        x = 200 + k * 34
        stroke(line((x, 830), (x + rnd.uniform(-30, 30), 700 + rnd.uniform(-40, 40))), "#ffb35c", 9, alpha=0.6)
    with styled(stroke_col="#ffd27a", jitter=2.5, double=True):
        stroke(smooth([(260, 840), (290, 760), (320, 800), (340, 720), (380, 800), (400, 840)], closed=False), "#ffd27a", 8)
    for (tx, ty) in ((1700, 820), (1820, 840), (640, 830)):
        with styled(stroke_col="#9fd8a8", jitter=2.0, double=True):
            for kk in range(3):
                w_ = 70 - kk * 18
                yy = ty - kk * 55
                stroke(poly([(tx - w_, yy), (tx, yy - 90), (tx + w_, yy)]), "#9fd8a8", 7)
    for k in range(26):
        x, y = rnd.uniform(0, 1920), rnd.uniform(300, 820)
        r = rnd.uniform(6, 12)
        for a in (0, 60, 120):
            ra = math.radians(a + rnd.uniform(-10, 10))
            stroke(line((x - math.cos(ra) * r, y - math.sin(ra) * r), (x + math.cos(ra) * r, y + math.sin(ra) * r)), CHALK, 3,
                   alpha=0.8)
    with mono(SLATE), styled(widen=14):
        cast(None)
    with styled(**CHALK_STYLE):
        cast(None, snowball=False)
    hx, hy = hand("offer")
    with styled(stroke_col=CHALK, jitter=2.4, double=True, fill_alpha=0.92):
        A.snowball(None, 760 + hx * 1.45 + 20, 1010 + hy * 1.45, 0.8)
    text("Level 1:", 120, 120, 92, "Kalam-Bold.ttf", "#ffe38a", align="LEFT")
    text("The Stone Age", 120, 235, 150, "Kalam-Bold.ttf", CHALK, align="LEFT")
    with styled(stroke_col="#ff9d8a", jitter=3, double=True):
        stroke(smooth([(120, 330), (500, 316), (880, 330)], closed=False), "#ff9d8a", 8)
    text("20,000 years ago", 1500, 150, 64, "Kalam-Bold.ttf", "#bfe3ff", rot=-4)
    overlay("chalk_holes.png", 0.55)
    overlay("chalk_dust.png", 1.0)


# ================================================================== B) PAPER MUSEUM (cut paper)
PAPER = ["#f3ead7", "#e8d3b0", "#c9a477", "#d9785a", "#e8b04a", "#8fb3a0", "#7da3c4", "#5c7a8a", "#a3a6b0", "#6b4a36",
         "#f0c39a", "#b5523a", "#3e2c22", "#fbf6ec"]


def paper_cmap(c):
    r, g, b = hexrgb(c)
    best = min(PAPER, key=lambda p: sum((a - b_) ** 2 for a, b_ in zip(hexrgb(p), (r, g, b))))
    return best


def torn(pts, seed, amp=5, step=36, closed=True):
    rnd = random.Random(seed)
    out = []
    n = len(pts)
    for i in range(n if closed else n - 1):
        a, b = pts[i], pts[(i + 1) % n]
        m = max(1, int(math.dist(a, b) / step))
        for k in range(m):
            out.append((a[0] + (b[0] - a[0]) * k / m + rnd.uniform(-amp, amp),
                        a[1] + (b[1] - a[1]) * k / m + rnd.uniform(-amp, amp), "k"))
    return smooth(out, closed)


def paper_piece(parent, pts, col, seed=1, shadow=True, edge="#fbf6ec", sdx=9, sdy=11):
    geom = torn(pts, seed)
    if shadow:
        shape(geom, "#3a2a1a", None, 0, group(parent, sdx, sdy), alpha=0.22)
    shape(geom, edge, edge, 7, parent)
    shape(geom, col, None, 0, parent)
    return geom


def pin(parent, x, y, r=13):
    shape(circle(x + 3, y + 4, r), "#3a2a1a", None, 0, parent, alpha=0.3)
    shape(circle(x, y, r), "#d9a83a", "#6b4a20", 4, parent)
    shape(circle(x - 4, y - 4, r * 0.35), "#fff3c4", None, 0, parent)


PAPER_STYLE = dict(cmap=paper_cmap, stroke_col=lambda c: "#3e2c22" if hsv(c)[2] < 0.35 else c, lw_mul=0.42, jitter=1.2)


@shot
def b_paper():
    S2.full(None, "#a9c9dc")
    paper_piece(None, [(1480, 60), (1640, 40), (1720, 170), (1600, 280), (1460, 220)], "#f3ead7", 2)
    paper_piece(None, [(-60, 640), (160, 380), (380, 520), (640, 300), (900, 520), (1180, 360), (1460, 540), (1720, 340),
                       (1980, 520), (1980, 900), (-60, 900)], "#7da3c4", 3)
    for (px, py) in ((640, 300), (1720, 340), (160, 380)):
        paper_piece(None, [(px - 70, py + 70), (px, py), (px + 80, py + 76), (px + 20, py + 60)], "#f3ead7", 4, shadow=False)
    paper_piece(None, [(-60, 760), (300, 680), (800, 730), (1300, 670), (1980, 740), (1980, 900), (-60, 900)], "#b9cfd8", 5)
    for (tx, ty, s_) in ((1640, 800, 1.0), (1780, 820, 0.8), (1100, 760, 0.7)):
        paper_piece(None, [(tx - 80 * s_, ty), (tx, ty - 260 * s_), (tx + 80 * s_, ty)], "#8fb3a0", 6 + tx)
        paper_piece(None, [(tx - 12 * s_, ty), (tx + 12 * s_, ty), (tx + 12 * s_, ty + 40 * s_), (tx - 12 * s_, ty + 40 * s_)],
                    "#6b4a36", 7, shadow=False)
    paper_piece(None, [(-80, 880), (40, 380), (300, 300), (520, 420), (640, 640), (660, 880)], "#a3a6b0", 8)
    paper_piece(None, [(150, 880), (170, 640), (300, 540), (440, 640), (470, 880)], "#3e2c22", 9, shadow=False)
    paper_piece(None, [(230, 870), (250, 760), (300, 700), (340, 770), (380, 690), (410, 870)], "#d9785a", 10, shadow=False)
    paper_piece(None, [(270, 870), (290, 800), (320, 770), (350, 810), (370, 870)], "#e8b04a", 11, shadow=False)
    paper_piece(None, [(-80, 860), (400, 830), (900, 856), (1500, 828), (2000, 850), (2000, 1200), (-80, 1200)], "#f3ead7", 12)
    sh = group(None, 10, 12)
    with mono("#3a2a1a"), styled(widen=6, alpha_mul=0.3):
        cast(sh)
    with styled(**PAPER_STYLE):
        cast(None)
    for (x, y) in ((1420 + 150 * 0.66, 1010 - 436 * 0.66), (1420 - 150 * 0.66, 1010 - 436 * 0.66), (760 + 48 * 1.45, 1010 - 225 * 1.45),
                   (760 - 48 * 1.45, 1010 - 225 * 1.45)):
        pin(None, x, y)
    strip = group(None, 560, 190, rot=-2)
    paper_piece(strip, [(-470, -95), (470, -105), (480, 95), (-480, 100)], "#fbf6ec", 13)
    text("LEVEL 1 · THE STONE AGE", 0, -10, 92, FONT_TITLE, "#3e2c22", parent=strip)
    text("20,000 years ago", 0, 62, 44, FONT_HAND, "#8a6a4a", parent=strip)
    for (tx, ty, r) in ((-470, -100, -30), (470, -105, 25)):
        tp = group(strip, tx, ty, rot=r)
        shape(rect(-60, -18, 120, 36), "#e8d3b0", None, 0, tp, alpha=0.75)
    overlay("paper.png", 1.0)


# ================================================================== C) STICKER POP
def sticker(build, x, y, rot=0.0, s=1.0, border=30, shadow=(10, 14), col="#1b2a4a"):
    g = group(None, x, y, rot=rot, s=s)
    with mono(col), styled(widen=border, alpha_mul=0.22):
        build(group(g, shadow[0], shadow[1]))
    with mono(WHITE), styled(widen=border):
        build(group(g))
    build(group(g))
    return g


def cave_mound(p):
    shape(smooth([(-260, 0), (-250, -220), (-120, -330), (60, -340), (220, -240), (270, 0)]), "#9a9cab", INK, 10, p)
    shape(smooth([(-200, -200), (-110, -290), (40, -300), (-60, -260)]), "#b8bac6", None, 0, p)
    shape(smooth([(-260, -140), (-150, -300), (60, -330), (230, -230), (200, -210), (40, -290), (-130, -270), (-240, -110)]), WHITE,
          INK, 8, p)
    shape(smooth([(-130, 0, "k"), (-120, -150), (0, -210), (120, -150), (130, 0, "k")]), "#2a1f2b", INK, 9, p)
    shape(circle(0, -60, 110), Grad([(0, "#ffb347", 0.7), (1, "#ffb347", 0.0)], (0, -60), radial=True, r=110), None, 0, p)
    shape(smooth([(-50, 0), (-56, -60), (-20, -100, "k"), (0, -60), (24, -120, "k"), (52, -50), (46, 0)]), "#ff7a1e", INK, 6, p)
    shape(smooth([(-24, 0), (-24, -40), (0, -70, "k"), (14, -40), (24, 0)]), "#ffd23a", None, 0, p)


def flake(p):
    for a in (0, 60, 120):
        ra = math.radians(a)
        stroke(line((-math.cos(ra) * 40, -math.sin(ra) * 40), (math.cos(ra) * 40, math.sin(ra) * 40)), "#7cc4f5", 12, p)
    shape(circle(0, 0, 12), WHITE, "#7cc4f5", 5, p)


@shot
def c_sticker():
    S2.full(None, "#cde9ff")
    for x in range(0, 1960, 64):
        for y in range(0, 1100, 64):
            shape(circle(x, y, 3.5), WHITE, None, 0, alpha=0.7)
    sticker(cave_mound, 330, 900, -4, 1.0)
    sticker(lambda p: S2.pine2(p, 0, 0, 0.9), 1780, 960, 6)
    for (x, y, r, s_) in ((1180, 420, 15, 0.8), (620, 420, -10, 0.6), (1720, 330, 8, 0.7)):
        sticker(flake, x, y, r, s_, border=18)

    def stick(p):
        Stick2(p, 0, 0, 1.45, arms="offer", eyes="pin", mouth="grit")
        hx, hy = hand("offer")
        A.snowball(p, hx * 1.45 + 20, hy * 1.45, 0.8)
    sticker(stick, 780, 1000, 5)
    sticker(lambda p: Caveman(p, 0, 0, 0.66, arms="hip|present", eyes="happy", brows="raised", mouth="grin"), 1380, 1010, -4)

    def title(p):
        text("LEVEL 1", 0, -70, 110, FONT_TITLE, "#ff5a4a", INK, 9, parent=p)
        text("THE STONE AGE", 0, 60, 150, FONT_TITLE, "#ffe066", INK, 11, parent=p)
    sticker(title, 760, 210, -3, border=34)

    def pill(p):
        shape(rrect(-230, -46, 460, 92, 46), "#3d8bfd", INK, 7, p)
        text("20,000 YEARS AGO", 0, 0, 52, FONT_TITLE, WHITE, parent=p)
    sticker(pill, 1420, 230, 6, border=20)


# ================================================================== D) RISO ZINE
PINK, TEAL, YELLOW, NAVY, RPAPER = "#ff48b0", "#0078bf", "#ffe800", "#22306b", "#f5efe2"


def _mixh(a, b, t):
    ra, rb = hexrgb(a), hexrgb(b)
    return rgbhex(*[x + (y - x) * t for x, y in zip(ra, rb)])


def riso_cmap(c):
    h, s, v = hsv(c)
    if v < 0.25:
        return NAVY
    if s < 0.13:
        return RPAPER if v > 0.86 else _mixh(TEAL, RPAPER, 0.35 + 0.5 * v)
    light = 0.15 + 0.6 * max(0, v - s * 0.5)
    if h < 0.04 or h > 0.88:
        base = PINK
    elif h < 0.09:
        base = "#ff6c5c"
    elif h < 0.17:
        base = YELLOW if v > 0.7 else "#ffb000"
    elif h < 0.45:
        base = "#2aa58a"
    elif h < 0.72:
        base = TEAL
    else:
        base = "#8a5ad1"
    if s < 0.45:
        return _mixh(base, RPAPER, min(0.8, light + 0.25))
    return _mixh(base, RPAPER, light * 0.5)


RISO_STYLE = dict(cmap=riso_cmap, stroke_col=lambda c: NAVY if hsv(c)[2] < 0.35 else c, lw_mul=0.85, fill_offset=(8, 6),
                  jitter=0.8)


@shot
def d_riso():
    with styled(**RISO_STYLE):
        S2.snowscape(None)
        cast(None)
    with clipping(("rect", -10, -10, 1930, 560)):
        overlay("halftone.png", 0.45)
    g1 = group(None, 120 + 9, 150 + 7)
    text("LEVEL 1", 0, 0, 110, FONT_TITLE, PINK, align="LEFT", parent=g1)
    text("THE STONE AGE", 0, 120, 170, FONT_TITLE, PINK, align="LEFT", parent=g1)
    g2 = group(None, 120, 150)
    text("LEVEL 1", 0, 0, 110, FONT_TITLE, NAVY, align="LEFT", parent=g2, alpha=0.92)
    text("THE STONE AGE", 0, 120, 170, FONT_TITLE, TEAL, align="LEFT", parent=g2, alpha=0.9)
    tag = group(None, 1560, 180, rot=-6)
    shape(rrect(-220, -50, 440, 100, 12), YELLOW, None, 0, tag)
    shape(rrect(-212, -44, 440, 100, 12), None, NAVY, 5, tag)
    text("20,000 YEARS AGO", 0, 4, 54, FONT_TITLE, NAVY, parent=tag)
    overlay("riso_grain.png", 1.0)
    overlay("riso_light.png", 0.8)


SHOTS = [(0, 1, a_chalk), (1, 2, b_paper), (2, 3, c_sticker), (3, 4, d_riso)]
