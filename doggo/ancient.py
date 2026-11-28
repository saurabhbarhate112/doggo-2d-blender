"""Props + animals for the 'ancient humans without toilet paper' video.
Every function: (parent, x, y, s=1, rot=0, ...) -> group, drawn around its own origin (bottom-centre for things that
stand on the ground, centre otherwise).  Sizes are 1080p screen px at s=1."""
import math
import random
from .core import *
from .hosts import tube, blob, bone, bell, leopard_spots, face_part, INK, WHITE, MOUTH, TONGUE, BLUSH

PAPER = "#fbf7ee"
CARD = "#c9a26b"
CARD_D = "#9c7444"
MARBLE = "#f3efe6"
MARBLE_D = "#d9d2c3"
WOOD = "#b07a45"
WOOD_D = "#7d5229"
TERRA = "#d9733a"
GOLD = "#f2c230"
GREEN = "#5fae3a"


def G(parent, x, y, s=1.0, rot=0, name=None):
    return group(parent, x, y, rot=rot, s=s, name=name)


def stink(parent, x, y, s=1.0, col="#7dbb3c", n=3, alpha=0.9):
    g = G(parent, x, y, s)
    for k in range(n):
        dx = (k - (n - 1) / 2) * 36
        stroke(smooth([(dx, 0), (dx - 14, -30), (dx + 10, -60), (dx - 8, -92), (dx + 6, -118)], closed=False), col, 9, g,
               alpha=alpha)
    return g


def sweat(parent, x, y, s=1.0):
    g = G(parent, x, y, s)
    shape(smooth([(0, -26, "k"), (14, 2), (8, 16), (-8, 16), (-14, 2)]), "#8fd4ff", INK, 5, g)
    shape(circle(-4, 4, 4), WHITE, None, 0, g)
    return g


def motion_lines(parent, x, y, s=1.0, n=3, length=90, rot=0, col=INK):
    g = G(parent, x, y, s, rot)
    for k in range(n):
        stroke(line((0, k * 26 - (n - 1) * 13), (length - k % 2 * 25, k * 26 - (n - 1) * 13)), col, 7, g)
    return g


def qmark(parent, x, y, s=1.0, col=INK, rot=0):
    g = G(parent, x, y, s, rot)
    text("?", 0, 0, 120, FONT_TITLE, col, INK if col != INK else None, 7 if col != INK else 0, g)
    return g


def holy_glow(parent, x, y, r=260, col="#fff3a6", n=14, alpha=0.55):
    g = G(parent, x, y)
    for k in range(n):
        a0 = 2 * math.pi * k / n
        a1 = a0 + math.pi / n * 0.8
        shape(poly([(0, 0), (math.cos(a0) * r * 2.2, math.sin(a0) * r * 2.2), (math.cos(a1) * r * 2.2, math.sin(a1) * r * 2.2)]),
              col, None, 0, g, alpha=alpha * 0.6)
    shape(circle(0, 0, r), Grad([(0, col, alpha), (1, col, 0.0)], (0, 0), radial=True, r=r), None, 0, g)
    return g


def sparkle4(parent, x, y, r=26, col="#fff27a"):
    g = G(parent, x, y)
    shape(smooth([(0, -r, "k"), (r * 0.22, -r * 0.22), (r, 0, "k"), (r * 0.22, r * 0.22), (0, r, "k"), (-r * 0.22, r * 0.22),
                  (-r, 0, "k"), (-r * 0.22, -r * 0.22)]), col, INK, 4, g)
    return g


# ================================================================ bathroom / toilet paper
def toilet(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s, name="toilet")
    shape(rrect(-150, -600, 300, 230, 26), WHITE, INK, 12, g)
    shape(rrect(-166, -620, 332, 40, 14), WHITE, INK, 12, g)
    shape(rrect(90, -560, 46, 16, 8), "#c9ced6", INK, 6, g)
    shape(smooth([(-150, -360), (150, -360), (120, -210), (60, -120), (70, 0, "k"), (-70, 0, "k"), (-60, -120), (-120, -210)]),
          WHITE, INK, 12, g)
    shape(ellipse(0, -360, 200, 46), WHITE, INK, 12, g)
    shape(ellipse(0, -360, 150, 28), "#dbe8f2", INK, 8, g)
    stroke(smooth([(-100, -300), (-60, -200)], closed=False), "#e6edf3", 14, g)
    return g


def tp_holder(parent=None, x=0, y=0, s=1.0, state="empty", spin=False):
    """wall-mounted holder.  state: empty | full | over | under"""
    g = G(parent, x, y, s, name="tp_holder")
    shape(rrect(-130, -20, 260, 40, 14), "#c9ced6", INK, 9, g)
    stroke(line((-110, 0), (-110, 50)), "#c9ced6", 18, g)
    stroke(line((110, 0), (110, 50)), "#c9ced6", 18, g)
    roll = G(g, 0, 70, name="roll")
    if state == "empty":
        shape(rrect(-100, -40, 200, 80, 8), CARD, INK, 9, roll)
        shape(ellipse(100, 0, 16, 40), CARD_D, INK, 7, roll)
        for k in (-60, -10, 40):
            stroke(line((k, -40), (k + 30, 40)), CARD_D, 4, roll)
    else:
        shape(rrect(-100, -70, 200, 140, 10), WHITE, INK, 9, roll)
        shape(ellipse(100, 0, 24, 70), "#eef1f5", INK, 7, roll)
        shape(ellipse(100, 0, 10, 26), CARD, INK, 5, roll)
        if state in ("full", "over"):
            shape(poly([(-100, -70), (-100, 220), (60, 220), (60, -20)]), WHITE, INK, 8, g)
            for yy in (60, 140):
                stroke(line((-96, yy + 20), (56, yy + 20)), "#c9ced6", 4, g)
        elif state == "under":
            shape(poly([(-100, 66), (-100, 260), (60, 260), (60, 66)]), WHITE, INK, 8, g)
    return g


def tp_roll(parent=None, x=0, y=0, s=1.0, kind="full", rot=0, label=None):
    """upright roll, origin = bottom centre.  kind: full | empty | splinter | perforated | hedgehog"""
    g = G(parent, x, y, s, rot, name="tp_roll")
    W_, H_ = (120, 210) if kind != "empty" else (70, 210)
    col = CARD if kind == "empty" else (WHITE if kind != "splinter" else "#f2ead8")
    if kind in ("splinter", "hedgehog"):
        rnd = random.Random(3)
        for k in range(26):
            yy = -rnd.uniform(20, H_ - 20)
            sd = rnd.choice((-1, 1))
            ln = rnd.uniform(40, 80) if kind == "hedgehog" else rnd.uniform(24, 44)
            a = math.radians(rnd.uniform(-35, 35))
            x0 = sd * (W_ - 6)
            shape(poly([(x0, yy - 8), (x0 + sd * math.cos(a) * ln, yy + math.sin(a) * ln), (x0, yy + 8)]), "#b98c5a", INK, 5, g)
        if kind == "hedgehog":
            for k in range(14):
                xx = -W_ + 20 + k * (2 * W_ - 40) / 13
                ln = rnd.uniform(40, 80)
                shape(poly([(xx - 8, -H_ + 6), (xx + rnd.uniform(-20, 20), -H_ - ln), (xx + 8, -H_ + 6)]), "#b98c5a", INK, 5, g)
    shape(rect(-W_, -H_, 2 * W_, H_), col, None, 0, g)
    shape(ellipse(0, 0, W_, W_ * 0.28), col, INK, 10, g)
    shape(rect(-W_, -H_, 2 * W_, H_), col, None, 0, g)
    stroke(line((-W_, -H_), (-W_, 0)), INK, 10, g)
    stroke(line((W_, -H_), (W_, 0)), INK, 10, g)
    shape(ellipse(0, -H_, W_, W_ * 0.28), mix(col, "#ffffff", 0.3) if kind != "empty" else CARD_D, INK, 10, g)
    shape(ellipse(0, -H_, W_ * 0.36 if kind != "empty" else W_ * 0.72, W_ * 0.1 if kind != "empty" else W_ * 0.2),
          CARD_D if kind != "empty" else "#6e4e2a", INK, 7, g)
    if kind == "empty":
        for k in (-40, 0, 40):
            stroke(line((k - 20, -H_ + 30), (k + 20, -20)), CARD_D, 4, g)
    if kind in ("full", "perforated"):
        stroke(smooth([(-W_ + 18, -H_ + 30), (-W_ + 22, -40)], closed=False), "#eef1f5", 14, g)
    if kind == "perforated":
        for yy in (-150, -90, -30):
            for k in range(7):
                shape(circle(-W_ + 16 + k * 34, yy, 4), "#9aa3ad", None, 0, g)
    if label:
        shape(rect(-W_, -H_ * 0.62, 2 * W_, 64), "#e8302a", INK, 6, g)
        text(label, 0, -H_ * 0.62 + 32, 44, FONT_TITLE, WHITE, parent=g)
    return g


# ================================================================ nature
def leaf(parent=None, x=0, y=0, s=1.0, rot=0, kind="plain", face=None):
    """kind: plain | mullein | nettle | big.  origin = leaf centre"""
    g = G(parent, x, y, s, rot, name="leaf")
    if kind == "nettle":
        pts = []
        n = 18
        for k in range(n + 1):
            u = k / n
            yy = -170 + 340 * u
            w_ = 95 * math.sin(math.pi * min(1, u * 1.08)) ** 0.8
            pts.append((w_ + (14 if k % 2 else 0), yy, "k"))
        pts2 = [(-p[0], p[1], "k") for p in reversed(pts)]
        shape(smooth(pts + pts2), "#3f8f3a", INK, 9, g)
        stroke(line((0, -160), (0, 200)), "#2a6a27", 7, g)
        for k in range(5):
            yy = -110 + k * 55
            for sd in (-1, 1):
                stroke(line((0, yy), (sd * 60, yy - 30)), "#2a6a27", 5, g)
        rnd = random.Random(5)
        for k in range(22):
            px_, py_ = rnd.uniform(-70, 70), rnd.uniform(-140, 140)
            stroke(line((px_, py_), (px_ + rnd.uniform(-6, 6), py_ - 16)), WHITE, 3, g)
        stroke(line((0, 170), (0, 240)), "#2a6a27", 10, g)
    elif kind == "mullein":
        rnd = random.Random(2)
        pts = []
        for k in range(36):
            a = 2 * math.pi * k / 36
            r = 1 + rnd.uniform(-0.03, 0.03)
            pts.append((math.cos(a) * 120 * r, math.sin(a) * 200 * r))
        shape(smooth(pts), "#a9c79a", INK, 9, g)
        shape(ellipse(-30, -40, 60, 110), "#bcd6ae", None, 0, g)
        stroke(line((0, -180), (0, 230)), "#7fa36d", 8, g)
        for k in range(6):
            yy = -130 + k * 50
            for sd in (-1, 1):
                stroke(smooth([(0, yy), (sd * 50, yy - 18), (sd * 90, yy - 50)], closed=False), "#7fa36d", 5, g)
        for k in range(60):
            a = 2 * math.pi * k / 60
            px_, py_ = math.cos(a) * 120, math.sin(a) * 200
            stroke(line((px_, py_), (px_ * 1.1, py_ * 1.06)), "#7fa36d", 3, g)
        for k in range(40):
            shape(circle(rnd.uniform(-90, 90), rnd.uniform(-160, 160), 2.5), WHITE, None, 0, g, alpha=0.7)
    else:
        shape(smooth([(0, -170, "k"), (90, -60), (80, 80), (0, 170, "k"), (-80, 80), (-90, -60)]),
              "#6cc04a" if kind == "plain" else "#4fae3a", INK, 9, g)
        stroke(line((0, -150), (0, 210)), "#3f8f2f", 7, g)
        for k in range(4):
            yy = -90 + k * 55
            for sd in (-1, 1):
                stroke(line((0, yy), (sd * 50, yy - 26)), "#3f8f2f", 5, g)
    if face:
        fk = dict(L=(-34, -30), R=(34, -30), er=11, by=26, bw=18, M=(0, 20), mw=30, lw=7)
        for slot, val in (("eyes", face.get("eyes", "dot")), ("brows", face.get("brows", "none")), ("mouth", face.get("mouth", "smile"))):
            face_part(slot, val, g, fk)
    return g


def cowboy_hat(parent=None, x=0, y=0, s=1.0, rot=0, col="#a86a35"):
    g = G(parent, x, y, s, rot)
    shape(smooth([(-150, 0), (-120, -26), (-60, -20), (0, -16), (60, -20), (120, -26), (150, 0), (100, 18), (-100, 18)]), col, INK, 8, g)
    shape(smooth([(-80, -16, "k"), (-70, -110), (-20, -120), (0, -100), (20, -120), (70, -110), (80, -16, "k")]), col, INK, 8, g)
    stroke(line((-78, -34), (78, -34)), mix(col, INK, 0.4), 14, g)
    return g


def grass(parent=None, x=0, y=0, s=1.0, col="#4f9a2f", n=5, h=60):
    g = G(parent, x, y, s)
    for k in range(n):
        dx = (k - (n - 1) / 2) * 12
        stroke(smooth([(dx, 0), (dx + (k - n / 2) * 6, -h * 0.6), (dx + (k - n / 2) * 12, -h - (k % 2) * 16)], closed=False),
               col, 7, g)
    return g


def moss(parent=None, x=0, y=0, s=1.0, seeds=False, seed=4):
    g = G(parent, x, y, s, name="moss")
    shape(blob(0, 0, 100, seed=seed, n=11, jit=0.18), "#6fb34a", INK, 9, g)
    rnd = random.Random(seed)
    for k in range(40):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 80)
        px_, py_ = math.cos(a) * r, math.sin(a) * r * 0.85
        stroke(line((px_, py_), (px_ + rnd.uniform(-5, 5), py_ - 12)), "#3f7f2a", 4, g)
    if seeds:
        for k in range(10):
            a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 70)
            shape(ellipse(math.cos(a) * r, math.sin(a) * r * 0.8, 9, 6, rot=rnd.uniform(0, 180)),
                  rnd.choice(("#5b2a5e", "#8a5a32", "#c9a26b")), INK, 3, g)
    return g


def pebble(parent=None, x=0, y=0, s=1.0, col="#a9adb8", seed=1, rot=0, face=None):
    g = G(parent, x, y, s, rot, name="pebble")
    shape(blob(0, 0, 60, seed=seed, n=8, jit=0.14), col, INK, 8, g)
    shape(blob(-14, -16, 26, seed=seed + 3, n=6, jit=0.1), mix(col, WHITE, 0.35), None, 0, g)
    if face:
        fk = dict(L=(-18, -4), R=(18, -4), er=7, by=16, bw=10, M=(0, 18), mw=16, lw=5)
        for slot, val in (("eyes", face.get("eyes", "dot")), ("mouth", face.get("mouth", "smile")), ("brows", face.get("brows", "none"))):
            face_part(slot, val, g, fk)
    return g


def snowball(parent=None, x=0, y=0, s=1.0, sparkles=True):
    g = G(parent, x, y, s, name="snowball")
    shape(circle(0, 0, 80), Grad([(0, "#ffffff"), (1, "#cfe6f7")], (-30, -30), radial=True, r=120), INK, 9, g)
    for (px_, py_, r) in ((-30, -20, 14), (24, 18, 10), (10, -40, 8), (-20, 34, 9)):
        shape(circle(px_, py_, r), "#e3f1fb", None, 0, g)
    if sparkles:
        sparkle4(g, 70, -70, 20, "#bfe8ff")
        sparkle4(g, -86, 30, 14, "#bfe8ff")
    return g


def stream(parent=None, x=0, y=0, w=900, h=90):
    g = G(parent, x, y, name="stream")
    shape(smooth([(-w / 2, -h / 2), (-w / 4, -h / 2 - 10), (0, -h / 2), (w / 4, -h / 2 + 10), (w / 2, -h / 2),
                  (w / 2, h / 2), (w / 4, h / 2 + 10), (0, h / 2), (-w / 4, h / 2 - 10), (-w / 2, h / 2)]), "#6cc6f2", INK, 8, g)
    for k in range(6):
        xx = -w / 2 + 80 + k * (w - 160) / 5
        stroke(smooth([(xx - 40, (k % 2) * 16 - 8), (xx, (k % 2) * 16 - 16), (xx + 40, (k % 2) * 16 - 8)], closed=False), WHITE, 6, g)
    return g


def pine(parent=None, x=0, y=0, s=1.0, snow=True):
    g = G(parent, x, y, s)
    stroke(line((0, 0), (0, -60)), WOOD_D, 22, g)
    for k in range(3):
        yy = -60 - k * 90
        w_ = 150 - k * 36
        shape(poly([(-w_, yy), (w_, yy), (0, yy - 150)]), "#2f7a4a", INK, 8, g)
        if snow:
            shape(smooth([(-w_ * 0.5, yy - 75), (0, yy - 150, "k"), (w_ * 0.5, yy - 75), (w_ * 0.2, yy - 60), (0, yy - 75),
                          (-w_ * 0.2, yy - 60)]), WHITE, None, 0, g)
    return g


# ================================================================ Greece
def shard(parent=None, x=0, y=0, s=1.0, rot=0, seed=1):
    g = G(parent, x, y, s, rot, name="shard")
    rnd = random.Random(seed)
    pts = [(math.cos(2 * math.pi * k / 6) * 60 * rnd.uniform(0.7, 1.15), math.sin(2 * math.pi * k / 6) * 50 * rnd.uniform(0.7, 1.15),
            "k") for k in range(6)]
    shape(smooth(pts), TERRA, INK, 8, g)
    stroke(line((-50, -6), (50, -2)), INK, 9, g)
    for k in range(4):
        stroke(line((-36 + k * 24, 10), (-30 + k * 24, 26)), INK, 4, g)
    return g


def garlic(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="garlic")
    for k in range(6):
        stroke(line((-20 + k * 8, 70), (-26 + k * 10, 100)), "#d9cfa6", 4, g)
    shape(smooth([(0, -150, "k"), (40, -90), (100, -30), (110, 30), (70, 80), (0, 92), (-70, 80), (-110, 30), (-100, -30), (-40, -90)]),
          "#f7f1e3", INK, 9, g)
    for k in (-60, -20, 20, 60):
        stroke(smooth([(k * 0.2, -110), (k * 0.9, -20), (k * 0.8, 70)], closed=False), "#d8cdb6", 6, g)
    for k in (-40, 40):
        stroke(smooth([(k * 0.5, -60), (k * 1.1, 10), (k * 0.9, 60)], closed=False), "#c9a0d8", 6, g)
    stroke(line((0, -150), (0, -190)), "#c9bd8a", 14, g)
    return g


def kylix(parent=None, x=0, y=0, s=1.0, figure=True):
    """Greek drinking cup (red-figure style), origin = foot bottom"""
    g = G(parent, x, y, s, name="kylix")
    shape(ellipse(0, -10, 90, 18), TERRA, INK, 8, g)
    stroke(line((0, -14), (0, -70)), TERRA, 34, g)
    stroke(line((0, -14), (0, -70)), INK, 6, g)
    for sd in (-1, 1):
        stroke(smooth([(sd * 230, -190), (sd * 300, -200), (sd * 300, -150), (sd * 240, -150)], closed=False), INK, 30, g)
        stroke(smooth([(sd * 230, -190), (sd * 300, -200), (sd * 300, -150), (sd * 240, -150)], closed=False), "#1e1a18", 16, g)
    shape(path("M-260,-200 A260,130 0 0 0 260,-200 Z"), "#1e1a18", INK, 9, g)
    shape(path("M-230,-196 A230,100 0 0 0 230,-196 Z"), TERRA, None, 0, g)
    shape(ellipse(0, -200, 262, 26), "#1e1a18", INK, 8, g)
    if figure:   # tiny black-figure man wiping with a stone (discreet)
        fg = G(g, 0, -150, 0.9)
        shape(circle(-10, -50, 14), "#1e1a18", None, 0, fg)
        stroke(smooth([(-10, -36), (-4, 0), (10, 20)], closed=False), "#1e1a18", 10, fg)
        stroke(smooth([(-4, 0), (-30, 16), (-26, 36)], closed=False), "#1e1a18", 9, fg)
        stroke(smooth([(10, 20), (30, 36)], closed=False), "#1e1a18", 9, fg)
        stroke(smooth([(-6, -20), (20, -4), (30, 8)], closed=False), "#1e1a18", 8, fg)
        shape(circle(34, 10, 7), "#1e1a18", None, 0, fg)
        for k in range(8):
            stroke(line((-200 + k * 52, -180), (-180 + k * 52, -180)), "#1e1a18", 6, g)
    return g


def column(parent=None, x=0, y=0, h=520, s=1.0, col=MARBLE):
    g = G(parent, x, y, s, name="column")
    shape(rect(-70, -30, 140, 30), col, INK, 8, g)
    shape(rect(-52, -h + 50, 104, h - 80), col, INK, 8, g)
    for k in (-30, -10, 10, 30):
        stroke(line((k, -h + 60), (k, -40)), MARBLE_D, 5, g)
    shape(rect(-76, -h + 20, 152, 34), col, INK, 8, g)
    for sd in (-1, 1):
        shape(circle(sd * 64, -h + 40, 20), col, INK, 7, g)
        stroke(path(f"M{sd*64},{-h+30} A8,8 0 1 1 {sd*64+0.1},{-h+30}"), INK, 4, g)
    return g


def temple(parent=None, x=0, y=0, s=1.0, n=6):
    g = G(parent, x, y, s, name="temple")
    w = 160 * n
    for k in range(3):
        shape(rect(-w / 2 - 40 - k * 20, -30 + k * -0 - (2 - k) * 26, w + 80 + k * 40, 30), MARBLE, INK, 7, g)
    for k in range(n):
        column(g, -w / 2 + 80 + k * 160, -80, 480, 1.0)
    shape(rect(-w / 2 - 30, -620, w + 60, 60), MARBLE, INK, 8, g)
    for k in range(12):
        stroke(line((-w / 2 + k * (w / 11), -610), (-w / 2 + k * (w / 11), -570)), MARBLE_D, 6, g)
    shape(poly([(-w / 2 - 50, -620), (w / 2 + 50, -620), (0, -800)]), MARBLE, INK, 8, g)
    shape(poly([(-w / 2 + 30, -640), (w / 2 - 30, -640), (0, -760)]), "#e8e1d0", None, 0, g)
    return g


def mask(parent=None, x=0, y=0, s=1.0, kind="comedy", rot=0):
    g = G(parent, x, y, s, rot)
    col = "#ffd75e" if kind == "comedy" else "#7fc4ff"
    shape(smooth([(-90, -110), (90, -110), (110, 0), (60, 110), (0, 130), (-60, 110), (-110, 0)]), col, INK, 9, g)
    if kind == "comedy":
        for sd in (-1, 1):
            shape(path(f"M{sd*40-26},-30 A26,20 0 0 1 {sd*40+26},-30 Z"), INK, None, 0, g)
        shape(path("M-55,30 L55,30 A55,50 0 0 1 -55,30 Z"), INK, None, 0, g)
    else:
        for sd in (-1, 1):
            shape(path(f"M{sd*40-26},-26 A26,20 0 0 0 {sd*40+26},-26 Z"), INK, None, 0, g)
        shape(path("M-50,70 L50,70 A50,46 0 0 0 -50,70 Z"), INK, None, 0, g)
    return g


# ================================================================ Rome
def latrine_bench(parent=None, x=0, y=0, w=1500, holes=5, s=1.0, sponges=0, water=True):
    """front view of a Roman multi-seat marble latrine (origin = floor centre)"""
    g = G(parent, x, y, s, name="latrine")
    top = -300
    shape(rect(-w / 2, top + 40, w, 260), "#e9e2d2", INK, 10, g)
    for k in range(9):
        stroke(line((-w / 2 + 40 + k * w / 9, top + 60), (-w / 2 + 70 + k * w / 9, top + 290)), MARBLE_D, 4, g)
    shape(rect(-w / 2 - 20, top, w + 40, 60), MARBLE, INK, 10, g)
    gap = w / holes
    for k in range(holes):
        cx = -w / 2 + gap * (k + 0.5)
        shape(ellipse(cx, top + 24, 46, 16), "#2a221c", INK, 6, g)
        shape(rect(cx - 22, top + 30, 44, 30), "#2a221c", None, 0, g)
        shape(rrect(cx - 30, top + 60, 60, 170, 20), "#2a221c", INK, 6, g)
    if water:
        shape(rect(-w / 2 - 20, -30, w + 40, 40), "#7fd0f5", INK, 8, g)
        for k in range(8):
            xx = -w / 2 + 60 + k * w / 8
            stroke(smooth([(xx - 30, -10), (xx, -20), (xx + 30, -10)], closed=False), WHITE, 5, g)
    for k in range(sponges):
        cx = -w / 2 + gap * (k + 0.5)
        tersorium(g, cx + 50, -24, 0.55, rot=-28)
    return g


def tersorium(parent=None, x=0, y=0, s=1.0, rot=0, wet=False):
    """sponge on a stick; origin = handle end"""
    g = G(parent, x, y, s, rot, name="tersorium")
    tube([(0, 0), (0, -300)], WOOD, 22, g, lw=7)
    stroke(line((-4, -40), (-4, -270)), "#d29a62", 5, g)
    sp = blob(0, -360, 72, seed=6, n=12, jit=0.16)
    shape(sp, "#f0cf6a", INK, 9, g)
    rnd = random.Random(8)
    for k in range(14):
        a, r = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, 52)
        shape(ellipse(math.cos(a) * r, -360 + math.sin(a) * r, rnd.uniform(5, 10), rnd.uniform(4, 8)), "#c9a33a", None, 0, g)
    if wet:
        for (dx, dy) in ((-30, -280), (20, -270), (50, -300)):
            shape(smooth([(dx, dy - 20, "k"), (dx + 9, dy), (dx, dy + 10), (dx - 9, dy)]), "#7fd0f5", INK, 4, g)
    return g


def flame(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="flame")
    shape(smooth([(-80, 0), (-100, -90), (-60, -150), (-50, -230, "k"), (-10, -160), (20, -260, "k"), (50, -150), (90, -180, "k"),
                  (100, -80), (80, 0)]), "#ff7a1e", INK, 9, g)
    shape(smooth([(-46, 0), (-56, -70), (-20, -120, "k"), (6, -80), (30, -140, "k"), (52, -60), (46, 0)]), "#ffd23a", None, 0, g)
    return g


def fortuna(parent=None, x=0, y=0, s=1.0):
    """little altar with a statuette of Fortuna (wheel + cornucopia) and candles; origin = floor"""
    g = G(parent, x, y, s, name="fortuna")
    shape(rect(-120, -200, 240, 200), MARBLE, INK, 9, g)
    shape(rect(-140, -230, 280, 36), MARBLE, INK, 9, g)
    text("FORTVNA", 0, -110, 36, FONT_SANS, "#8a6d3a", parent=g)
    st = G(g, 0, -230)
    shape(smooth([(-40, 0), (-50, -120), (-36, -200), (0, -220), (36, -200), (50, -120), (40, 0)]), "#f7f3ea", INK, 8, st)
    shape(circle(0, -250, 32), "#f7f3ea", INK, 8, st)
    shape(circle(-70, -60, 40), None, INK, 8, st)
    for k in range(4):
        a = math.pi * k / 4
        stroke(line((-70 + math.cos(a) * 40, -60 + math.sin(a) * 40), (-70 - math.cos(a) * 40, -60 - math.sin(a) * 40)), INK, 4, st)
    shape(smooth([(40, -150), (90, -190), (100, -230, "k"), (70, -200), (50, -170)]), GOLD, INK, 6, st)
    for k, cx in enumerate((-100, 100)):
        shape(rect(cx - 12, -290, 24, 60), "#fff8e6", INK, 5, g)
        shape(smooth([(cx, -330, "k"), (cx + 10, -302), (cx, -290), (cx - 10, -302)]), "#ffb02e", None, 0, g)
    return g


def rat(parent=None, x=0, y=0, s=1.0, toga=True, wave=True, flip=False):
    g = G(parent, x, y, (-s if flip else s, s), name="rat")
    stroke(smooth([(60, -20), (140, -10), (190, -60), (220, -40)], closed=False), "#f3a5b5", 12, g)
    shape(smooth([(-80, -10), (-70, -120), (0, -160), (70, -110), (80, -10)]), "#9aa0ab", INK, 8, g)
    if toga:
        shape(smooth([(-74, -60), (70, -110), (78, -10), (-80, -10)]), WHITE, INK, 7, g)
        stroke(line((-74, -60), (70, -110)), "#c43a3a", 10, g)
    shape(circle(0, -200, 64), "#9aa0ab", INK, 8, g)
    for sd in (-1, 1):
        shape(circle(sd * 54, -256, 32), "#9aa0ab", INK, 7, g)
        shape(circle(sd * 54, -256, 18), "#f3a5b5", None, 0, g)
    shape(smooth([(-30, -196), (0, -150), (30, -196)]), "#9aa0ab", None, 0, g)
    shape(circle(0, -150, 12), "#f3a5b5", INK, 5, g)
    for sd in (-1, 1):
        shape(circle(sd * 22, -214, 8), INK, None, 0, g)
        for k in (-1, 1):
            stroke(line((sd * 14, -160), (sd * 70, -170 + k * 12)), INK, 3, g)
    for k in range(3):
        shape(rect(-12 + k * 10, -146, 8, 14), WHITE, None, 0, g)
    if wave:
        stroke(smooth([(60, -90), (110, -150), (120, -210)], closed=False), "#9aa0ab", 14, g)
        shape(circle(122, -220, 14), "#f3a5b5", INK, 5, g)
    if toga:
        for k in range(5):
            a = math.radians(200 + k * 35)
            shape(ellipse(math.cos(a) * 64, -200 + math.sin(a) * 62, 14, 7, rot=math.degrees(a) + 90), GREEN, INK, 3, g)
    return g


def snake(parent=None, x=0, y=0, s=1.0, flip=False):
    g = G(parent, x, y, (-s if flip else s, s), name="snake")
    pts = [(-160, 0), (-80, -30), (0, 0), (80, 30), (130, -20), (140, -120)]
    tube(pts, "#6cc04a", 36, g, lw=8)
    for p in pts[:-1]:
        shape(circle(p[0], p[1], 6), "#3f8f2f", None, 0, g)
    shape(ellipse(150, -150, 46, 36), "#6cc04a", INK, 8, g)
    for sd in (-1, 1):
        shape(circle(150 + sd * 18, -164, 7), INK, None, 0, g)
    stroke(smooth([(190, -140), (230, -136), (244, -150)], closed=False), "#e8302a", 5, g)
    stroke(smooth([(230, -136), (246, -124)], closed=False), "#e8302a", 5, g)
    return g


def spider(parent=None, x=0, y=0, s=1.0, thread=0):
    g = G(parent, x, y, s, name="spider")
    if thread:
        stroke(line((0, -thread), (0, -40)), INK, 3, g)
    for sd in (-1, 1):
        for k in range(4):
            a = -0.9 + k * 0.5
            stroke(smooth([(0, 0), (sd * 70 * math.cos(a), -30 + 60 * math.sin(a) - 30), (sd * 110 * math.cos(a * 0.8), 40 + 40 * math.sin(a))],
                          closed=False), INK, 7, g)
    shape(circle(0, 0, 46), "#2a2a33", INK, 7, g)
    for sd in (-1, 1):
        shape(circle(sd * 16, -10, 12), WHITE, None, 0, g)
        shape(circle(sd * 16, -8, 5), INK, None, 0, g)
    return g


# ================================================================ China
def hygiene_stick(parent=None, x=0, y=0, s=1.0, rot=0, poop=False):
    g = G(parent, x, y, s, rot, name="hygiene_stick")
    tube([(0, 140), (0, -100)], "#c99a62", 24, g, lw=7)
    stroke(line((-4, 120), (-4, -60)), "#e0b885", 5, g)
    shape(smooth([(-30, -90), (30, -90), (36, -170), (0, -200), (-36, -170)]), "#efe3c4", INK, 8, g)
    for k in range(3):
        stroke(line((-30, -110 - k * 24), (30, -100 - k * 24)), "#cdbb92", 5, g)
    if poop:
        shape(blob(6, -160, 26, seed=9, n=7, jit=0.25), "#7a4a22", None, 0, g, alpha=0.85)
        stink(g, 60, -190, 0.7)
    return g


def tweezers(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    stroke(line((-10, 0), (-4, -200)), "#c9ced6", 14, g)
    stroke(line((10, 0), (4, -200)), "#c9ced6", 14, g)
    stroke(line((-10, 0), (-4, -200)), INK, 3, g)
    return g


def microscope(parent=None, x=0, y=0, s=1.0, gross=False):
    g = G(parent, x, y, s, name="microscope")
    shape(rrect(-140, -40, 280, 40, 12), "#3b4252", INK, 9, g)
    stroke(smooth([(80, -40), (110, -160), (70, -300)], closed=False), INK, 44, g)
    stroke(smooth([(80, -40), (110, -160), (70, -300)], closed=False), "#4a5468", 30, g)
    shape(rect(-120, -160, 200, 20), "#3b4252", INK, 8, g)
    g2 = G(g, 0, -260, rot=-28)
    shape(rrect(-30, -160, 60, 220, 14), "#e9edf3", INK, 9, g2)
    shape(rrect(-22, -200, 44, 50, 8), "#3b4252", INK, 8, g2)
    shape(rrect(-20, 50, 40, 50, 8), "#3b4252", INK, 8, g2)
    if gross:
        for (dx, dy) in ((-60, -380), (40, -420)):
            stink(g, dx, dy, 1.0)
    return g


def worm_egg(parent=None, x=0, y=0, s=1.0, rot=0, mood="happy", suitcase=False, hat=False):
    """parasite egg (with its little lid) - cute"""
    g = G(parent, x, y, s, rot, name="egg")
    shape(ellipse(0, 0, 60, 84), "#e9d29a", INK, 8, g)
    shape(path("M-34,-66 A40,22 0 0 1 34,-66 Z"), "#d4b874", INK, 6, g)
    shape(ellipse(-20, -24, 14, 22), "#f6e6bd", None, 0, g)
    fk = dict(L=(-20, 0), R=(20, 0), er=8, by=18, bw=12, M=(0, 26), mw=20, lw=5)
    m = {"happy": ("dot", "smile"), "wave": ("happy", "grin"), "smug": ("half", "smirk"), "shock": ("wide", "o")}[mood]
    face_part("eyes", m[0], g, fk)
    face_part("mouth", m[1], g, fk)
    if suitcase:
        shape(rrect(40, 30, 70, 54, 8), "#c4603a", INK, 6, g)
        stroke(smooth([(56, 30), (60, 16), (90, 16), (94, 30)], closed=False), INK, 6, g)
        for k in range(3):
            shape(circle(54 + k * 20, 56, 5), "#f2c230", None, 0, g)
    if hat:
        shape(ellipse(0, -96, 70, 14), "#f0cf6a", INK, 5, g)
        shape(smooth([(-36, -100, "k"), (-28, -140), (28, -140), (36, -100, "k")]), "#f0cf6a", INK, 5, g)
    return g


def paper_sheet(parent=None, x=0, y=0, w=300, h=400, rot=0, col=PAPER, lines=0, curl=True, txt=None, tsize=40, tcol=INK):
    g = G(parent, x, y, rot=rot, name="sheet")
    pts = [(-w / 2, -h / 2, "k"), (w / 2, -h / 2, "k"), (w / 2, h / 2 - (30 if curl else 0), "k")]
    if curl:
        pts += [(w / 2 - 30, h / 2, "k")]
    pts += [(-w / 2, h / 2, "k")]
    shape(smooth(pts), col, INK, 8, g)
    if curl:
        shape(poly([(w / 2, h / 2 - 30), (w / 2 - 30, h / 2 - 30), (w / 2 - 30, h / 2)]), mix(col, INK, 0.12), INK, 6, g)
    for k in range(lines):
        yy = -h / 2 + 50 + k * (h - 100) / max(1, lines - 1)
        stroke(line((-w / 2 + 30, yy), (w / 2 - 40 - (k % 3) * 30, yy)), "#c9c2b0", 6, g)
    if txt:
        text(txt, 0, 0, tsize, FONT_TITLE, tcol, parent=g)
    return g


def perfume_cloud(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s, name="perfume")
    for (dx, dy, r) in ((-60, 0, 60), (0, -30, 70), (60, 0, 56), (0, 20, 60)):
        shape(circle(dx, dy, r), "#ffc8e6", None, 0, g, alpha=0.8)
    for (dx, dy) in ((-60, -40), (50, -50), (10, 30)):
        for k in range(5):
            a = 2 * math.pi * k / 5
            shape(circle(dx + math.cos(a) * 12, dy + math.sin(a) * 12, 9), "#ff7ab8", None, 0, g)
        shape(circle(dx, dy, 7), "#ffd23a", None, 0, g)
    sparkle4(g, 100, -70, 18)
    sparkle4(g, -110, -60, 14)
    return g


def scroll(parent=None, x=0, y=0, s=1.0, rot=0, txt=None, w=360, h=420, tsize=44, vertical_lines=0):
    g = G(parent, x, y, s, rot, name="scroll")
    shape(rect(-w / 2, -h / 2, w, h), "#f4e6c0", INK, 8, g)
    for sd in (-1, 1):
        shape(rrect(-w / 2 - 20, sd * h / 2 - 18, w + 40, 36, 18), "#c4603a", INK, 8, g)
    for k in range(vertical_lines):
        xx = w / 2 - 50 - k * 50
        for j in range(5):
            stroke(line((xx - 10, -h / 2 + 50 + j * 64), (xx + 10, -h / 2 + 80 + j * 64)), INK, 6, g)
    if txt:
        text(txt, 0, 0, tsize, FONT_HAND, INK, parent=g)
    return g


def brush(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    tube([(0, 0), (0, -220)], "#b07a45", 16, g, lw=6)
    shape(smooth([(-14, 0), (14, 0), (6, 60, "k"), (-6, 60)]), INK, None, 0, g)
    return g


def camel(parent=None, x=0, y=0, s=1.0, flip=False, bags=True):
    g = G(parent, x, y, (-s if flip else s, s), name="camel")
    C, CD = "#d9a75e", "#b5823e"
    for lx in (-110, -70, 70, 110):
        stroke(smooth([(lx, -200), (lx + 6, -100), (lx, 0)], closed=False), INK, 30, g)
        stroke(smooth([(lx, -200), (lx + 6, -100), (lx, 0)], closed=False), C if abs(lx) > 80 else CD, 18, g)
    shape(smooth([(-170, -200), (-150, -280), (-80, -300), (-40, -380), (0, -300), (40, -380), (90, -300), (150, -260),
                  (170, -200), (120, -170), (-120, -170)]), C, INK, 9, g)
    tube([(150, -250), (210, -330), (230, -400)], C, 46, g, lw=9)
    shape(smooth([(200, -420), (260, -440), (310, -410), (300, -380), (240, -380)]), C, INK, 9, g)
    shape(circle(258, -420, 7), INK, None, 0, g)
    if bags:
        shape(rrect(-60, -290, 120, 110, 16), "#c4603a", INK, 8, g)
        stroke(line((-60, -250), (60, -250)), GOLD, 8, g)
    return g


# ================================================================ Medieval
def castle(parent=None, x=0, y=0, s=1.0, garderobe=True, moat=True):
    """castle wall + tower, garderobe box on the wall, moat; origin = moat waterline centre"""
    g = G(parent, x, y, s, name="castle")
    ST, STD = "#c9c3b4", "#a8a192"
    shape(rect(-700, -900, 1400, 900), ST, INK, 10, g)
    for row in range(14):
        yy = -880 + row * 64
        for col in range(12):
            xx = -700 + col * 120 + (60 if row % 2 else 0)
            shape(rect(xx + 4, yy + 4, 112, 56), mix(ST, STD, (col * 7 + row * 3) % 5 / 8), None, 0, g)
    for k in range(12):
        shape(rect(-700 + k * 120, -960, 70, 70), ST, INK, 8, g)
    shape(rect(-700, -900, 1400, 900), None, INK, 10, g)
    shape(path("M-90,-560 L-90,-700 A60,60 0 0 1 30,-700 L30,-560 Z"), "#2a2520", INK, 8, g)
    if garderobe:
        gb = G(g, 420, -620, name="garderobe")
        shape(poly([(-110, 0), (110, 0), (80, 90), (-80, 90)]), STD, INK, 9, gb)
        shape(rect(-110, -200, 220, 200), ST, INK, 9, gb)
        shape(poly([(-130, -200), (130, -200), (0, -290)]), "#8a5a32", INK, 9, gb)
        shape(rect(-30, -150, 60, 90), "#2a2520", INK, 6, gb)
        shape(rect(-24, 90, 48, 620), "#3a332c", None, 0, gb, alpha=0.7)
    if moat:
        shape(rect(-900, 0, 1800, 260), "#5a8a7a", INK, 10, g)
        for k in range(10):
            xx = -820 + k * 170
            stroke(smooth([(xx - 40, 60 + (k % 3) * 50), (xx, 46 + (k % 3) * 50), (xx + 40, 60 + (k % 3) * 50)], closed=False),
                   "#86b4a4", 7, g)
    return g


def hay(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s, name="hay")
    shape(rrect(-140, -160, 280, 160, 30), "#e8c45a", INK, 9, g)
    rnd = random.Random(2)
    for k in range(40):
        xx, yy = rnd.uniform(-120, 120), rnd.uniform(-150, -10)
        stroke(line((xx, yy), (xx + rnd.uniform(-20, 20), yy + 14)), "#c9a33a", 4, g)
    for xx in (-60, 60):
        stroke(line((xx, -160), (xx, 0)), "#a8452f", 10, g)
    return g


def wool(parent=None, x=0, y=0, s=1.0, col="#f2efe6"):
    g = G(parent, x, y, s, name="wool")
    shape(circle(0, 0, 70), col, INK, 8, g)
    for k in range(5):
        a = k * 0.6
        stroke(path(f"M{-60+k*6},{-20+k*10} A70,50 0 0 1 {50-k*4},{-40+k*14}"), mix(col, INK, 0.2), 5, g)
    return g


def rag(parent=None, x=0, y=0, s=1.0, col="#b8a27a"):
    g = G(parent, x, y, s, name="rag")
    shape(smooth([(-90, -50), (-20, -70), (80, -56), (96, 20, "k"), (60, 40), (70, 60, "k"), (0, 48), (-70, 60, "k"), (-96, 10)]),
          col, INK, 8, g)
    for k in range(3):
        stroke(line((-60 + k * 50, -40), (-50 + k * 50, 30)), mix(col, INK, 0.25), 4, g)
    shape(circle(30, -10, 12), mix(col, INK, 0.2), None, 0, g)
    return g


def close_stool(parent=None, x=0, y=0, s=1.0):
    """Tudor velvet 'close stool' (box toilet), origin = floor"""
    g = G(parent, x, y, s, name="close_stool")
    shape(rect(-170, -300, 340, 300), "#8a1f2e", INK, 10, g)
    for k in range(9):
        for row in (-280, -20):
            shape(circle(-150 + k * 37.5, row, 7), GOLD, None, 0, g)
    shape(rrect(-190, -330, 380, 44, 12), "#a72a3c", INK, 10, g)
    shape(ellipse(0, -310, 90, 14), "#3a1a1f", None, 0, g)
    for sd in (-1, 1):
        shape(rect(sd * 150 - 16, -10, 32, 20), GOLD, INK, 5, g)
    return g


def basin(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    shape(path("M-110,0 L110,0 A110,60 0 0 1 -110,0 Z"), "#d9b85a", INK, 8, g)
    shape(ellipse(0, 0, 110, 22), "#e9cd78", INK, 8, g)
    shape(ellipse(0, 0, 80, 12), "#8fd4ff", None, 0, g)
    return g


def towel(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(rect(-60, -100, 120, 200), WHITE, INK, 8, g)
    for yy in (60, 76):
        stroke(line((-56, yy), (56, yy)), "#c43a3a", 6, g)
    return g


def book(parent=None, x=0, y=0, s=1.0, rot=0, title=None, col="#7a2a2a"):
    g = G(parent, x, y, s, rot, name="book")
    shape(rrect(-140, -190, 280, 380, 12), col, INK, 9, g)
    stroke(line((-110, -190), (-110, 190)), mix(col, INK, 0.3), 8, g)
    if title:
        shape(rect(-90, -110, 210, 120), "#f4e6c0", INK, 6, g)
        text(title, 15, -50, 40, FONT_TITLE, INK, parent=g)
    return g


def quill(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(smooth([(0, 0, "k"), (30, -80), (40, -200), (20, -260, "k"), (-6, -180), (-10, -80)]), WHITE, INK, 6, g)
    stroke(line((0, 0), (22, -250)), INK, 4, g)
    return g


def pillow(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(smooth([(-130, -70, "k"), (0, -56), (130, -70, "k"), (116, 0), (130, 70, "k"), (0, 56), (-130, 70, "k"), (-116, 0)]),
          "#b9d6ff", INK, 8, g)
    return g


def fancy_hat(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(ellipse(0, 0, 150, 30), "#4a3a8a", INK, 8, g)
    shape(smooth([(-90, -10, "k"), (-80, -110), (80, -110), (90, -10, "k")]), "#4a3a8a", INK, 8, g)
    stroke(smooth([(40, -100), (110, -190), (160, -170)], closed=False), "#ff7ab8", 20, g)
    return g


def goose(parent=None, x=0, y=0, s=1.0, mood="angry", flip=False, briefcase=False, honk=False):
    """white goose, side view facing right (flip for left); origin = feet"""
    g = G(parent, x, y, (-s if flip else s, s), name="goose")
    OR = "#ff9a1e"
    for lx in (-30, 20):
        stroke(line((lx, -110), (lx, -10)), OR, 12, g)
        shape(poly([(lx - 6, -12), (lx + 40, 0), (lx - 20, 4)]), OR, INK, 5, g)
    shape(smooth([(-200, -200), (-150, -260), (-40, -270), (60, -240), (110, -200), (90, -120), (0, -90), (-120, -100),
                  (-230, -150, "k"), (-250, -230, "k")]), WHITE, INK, 9, g)
    stroke(smooth([(-140, -200), (-60, -170), (30, -190)], closed=False), "#d9dde3", 9, g)
    stroke(smooth([(-120, -230), (-40, -200), (40, -215)], closed=False), "#d9dde3", 7, g)
    tube([(60, -230), (100, -330), (110, -430)], WHITE, 56, g, lw=9)
    shape(circle(120, -460, 52), WHITE, INK, 9, g)
    if honk:
        shape(poly([(156, -476), (250, -500), (230, -470)]), OR, INK, 6, g)
        shape(poly([(156, -450), (240, -420), (226, -446)]), OR, INK, 6, g)
    else:
        shape(smooth([(158, -480, "k"), (240, -470), (250, -456, "k"), (158, -440, "k")]), OR, INK, 6, g)
    shape(circle(128, -474, 9), INK, None, 0, g)
    if mood == "angry":
        stroke(line((100, -506), (150, -488)), INK, 9, g)
        for k in range(3):
            stroke(line((60 + k * 16, -560 - k * 6), (70 + k * 16, -530)), "#e8302a", 6, g)
    if briefcase:
        stroke(line((70, -200), (110, -150)), WHITE, 22, g)
        shape(rrect(70, -150, 120, 90, 10), "#6b4a2f", INK, 7, g)
        stroke(smooth([(105, -150), (110, -170), (150, -170), (155, -150)], closed=False), INK, 7, g)
        shape(rect(122, -114, 16, 10), GOLD, None, 0, g)
    return g


def cat(parent=None, x=0, y=0, s=1.0, mood="hiss", flip=False):
    g = G(parent, x, y, (-s if flip else s, s), name="cat")
    C = "#f0a24a"
    stroke(smooth([(-150, -120), (-230, -210), (-200, -300), (-170, -280)], closed=False), INK, 34, g)
    stroke(smooth([(-150, -120), (-230, -210), (-200, -300), (-170, -280)], closed=False), C, 20, g)
    for lx in (-110, -60, 60, 110):
        stroke(line((lx, -100), (lx, 0)), INK, 30, g)
        stroke(line((lx, -100), (lx, 0)), C, 18, g)
    arch = -60 if mood == "hiss" else 0
    shape(smooth([(-160, -110), (-120, -200 + arch), (0, -230 + arch), (120, -200 + arch), (160, -110), (0, -80)]), C, INK, 9, g)
    for k in range(3):
        stroke(line((-60 + k * 50, -220 + arch), (-50 + k * 50, -170 + arch)), "#c97a2a", 9, g)
    shape(circle(170, -200, 70), C, INK, 9, g)
    for sd in (-1, 1):
        shape(poly([(170 + sd * 30, -250), (170 + sd * 64, -300), (170 + sd * 64, -230)]), C, INK, 8, g)
    fk = dict(L=(146, -210), R=(196, -210), er=9, by=20, bw=14, M=(172, -176), mw=26, lw=6)
    face_part("eyes", "wide" if mood == "hiss" else "half", g, fk)
    face_part("brows", "angry" if mood == "hiss" else "none", g, fk)
    if mood == "hiss":
        shape(path("M150,-182 L194,-182 A22,22 0 0 1 150,-182 Z"), MOUTH, INK, 5, g)
        for sd in (-1, 1):
            shape(poly([(172 + sd * 14, -182), (172 + sd * 8, -168), (172 + sd * 20, -182)]), WHITE, None, 0, g)
        for k in range(3):
            stroke(line((-200, -80 - k * 40), (-260, -100 - k * 40)), INK, 6, g)
    for sd in (-1, 1):
        for k in (-1, 1):
            stroke(line((172 + sd * 20, -186), (172 + sd * 70, -190 + k * 12)), INK, 3, g)
    return g


def fly(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    for sd in (-1, 1):
        shape(ellipse(sd * 16, -20, 18, 12, rot=sd * 30), "#e3f1fb", INK, 4, g, alpha=0.85)
    shape(ellipse(0, 0, 20, 14), "#2a2a33", INK, 4, g)
    shape(circle(18, -4, 9), "#2a2a33", INK, 4, g)
    shape(circle(22, -6, 4), "#e8302a", None, 0, g)
    return g


# ================================================================ Farm America
def outhouse(parent=None, x=0, y=0, s=1.0, door_open=False):
    g = G(parent, x, y, s, name="outhouse")
    W1, WD = "#b07a45", "#8a5a32"
    shape(rect(-200, -560, 400, 560), W1, INK, 10, g)
    for k in range(1, 5):
        stroke(line((-200 + k * 80, -560), (-200 + k * 80, 0)), WD, 6, g)
    shape(poly([(-240, -540), (240, -540), (200, -640), (-200, -640)]), "#6b4a2f", INK, 10, g)
    if door_open:
        shape(rect(-150, -500, 300, 500), "#2a1d14", INK, 8, g)
        shape(poly([(-150, -500), (-300, -470), (-300, 30), (-150, 0)]), W1, INK, 8, g)
    else:
        shape(rect(-150, -500, 300, 500), mix(W1, WHITE, 0.08), INK, 8, g)
        shape(path("M-10,-420 A45,45 0 1 1 -10,-330 A34,34 0 1 0 -10,-420 Z"), "#2a1d14", None, 0, g)
        shape(circle(110, -250, 14), GOLD, INK, 5, g)
    return g


def corn_cob(parent=None, x=0, y=0, s=1.0, rot=0, col="dry"):
    """col: dry (tan, kernels removed) | red | white | yellow (fresh)"""
    g = G(parent, x, y, s, rot, name="corn")
    base = {"dry": "#d9b26e", "red": "#c43a3a", "white": "#f2ead8", "yellow": "#ffd23a"}[col]
    dark = mix(base, INK, 0.25)
    shape(smooth([(0, -200, "k"), (46, -150), (56, 0), (46, 150), (0, 190), (-46, 150), (-56, 0), (-46, -150)]), base, INK, 9, g)
    for row in range(14):
        yy = -170 + row * 25
        for k in range(-2, 3):
            xx = k * 18 + (9 if row % 2 else 0)
            if abs(xx) < 44 - abs(yy) * 0.06:
                if col == "yellow":
                    shape(ellipse(xx, yy, 8, 10), mix(base, WHITE, 0.2), dark, 2, g)
                else:
                    shape(ellipse(xx, yy, 6, 7), dark, None, 0, g)
    stroke(line((0, 190), (0, 230)), "#8a6a3a", 14, g)
    return g


def almanac(parent=None, x=0, y=0, s=1.0, rot=0, nail=True):
    g = G(parent, x, y, s, rot, name="almanac")
    shape(rect(-150, -200, 300, 400), "#f2df9a", INK, 9, g)
    shape(rect(-130, -120, 260, 110), "#f6ebc4", INK, 5, g)
    text("THE OLD", 0, -160, 26, FONT_SANS, INK, parent=g)
    text("FARMER'S", 0, -88, 40, FONT_TITLE, INK, parent=g)
    text("ALMANAC", 0, -40, 40, FONT_TITLE, INK, parent=g)
    shape(circle(0, 60, 40), "#f2c230", INK, 6, g)
    for k in range(8):
        a = 2 * math.pi * k / 8
        stroke(line((math.cos(a) * 46, 60 + math.sin(a) * 46), (math.cos(a) * 64, 60 + math.sin(a) * 64)), "#e8a210", 6, g)
    shape(circle(-110, -170, 16), "#3a2a20", INK, 5, g)
    if nail:
        shape(circle(-110, -176, 9), "#9aa3ad", INK, 4, g)
    return g


def newspaper(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="newspaper")
    shape(rect(-160, -210, 320, 420), "#ecebe4", INK, 8, g)
    text("DAILY NEWS", 0, -170, 40, FONT_TITLE, INK, parent=g)
    stroke(line((-140, -140), (140, -140)), INK, 5, g)
    for k in range(8):
        for c in (-1, 1):
            stroke(line((c * 75 - 60, -110 + k * 36), (c * 75 + 60, -110 + k * 36)), "#9b9a92", 7, g)
    return g


def catalog(parent=None, x=0, y=0, s=1.0, rot=0, glossy=False, open_=False):
    g = G(parent, x, y, s, rot, name="catalog")
    if open_:
        for sd in (-1, 1):
            shape(rect(sd * 160 - 160, -220, 320, 440), "#f7f3e6" if not glossy else "#ffffff", INK, 8, g)
        for k in range(4):
            for sd in (-1, 1):
                shape(rrect(sd * 160 - 130, -190 + k * 100, 90, 80, 8), "#d8e6f5", INK, 4, g)
                stroke(line((sd * 160 - 30, -170 + k * 100), (sd * 160 + 120, -170 + k * 100)), "#9b9a92", 6, g)
                text("$1", sd * 160 + 40, -130 + k * 100, 34, FONT_SANS, "#c43a3a", parent=g)
        if glossy:
            for k in range(3):
                shape(poly([(-300 + k * 200, -220), (-240 + k * 200, -220), (-320 + k * 200, 220), (-380 + k * 200, 220)]), WHITE,
                      None, 0, g, alpha=0.6)
            sparkle4(g, 250, -200, 30)
            sparkle4(g, -200, 150, 22)
    else:
        shape(rect(-180, -240, 360, 480), "#c4603a", INK, 9, g)
        for k in range(14):
            stroke(line((180, -236 + k * 34), (196, -230 + k * 34)), "#f2ead8", 6, g)
        shape(rect(-150, -200, 300, 140), "#f2ead8", INK, 6, g)
        text("SEARS", 0, -150, 56, FONT_TITLE, "#c43a3a", parent=g)
        text("CATALOGUE", 0, -95, 32, FONT_SANS, INK, parent=g)
        text("1,000+ PAGES", 0, 120, 36, FONT_HAND, "#f2ead8", parent=g)
    return g


def gayetty_box(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="gayetty")
    shape(rect(-200, -150, 400, 300), "#e9dcc0", INK, 10, g)
    shape(rect(-180, -130, 360, 260), None, "#8a5a32", 5, g)
    text("GAYETTY'S", 0, -80, 52, FONT_TITLE, "#7a2a2a", parent=g)
    text("MEDICATED", 0, -20, 40, FONT_SANS, INK, parent=g)
    text("PAPER", 0, 30, 54, FONT_TITLE, INK, parent=g)
    text("for the water-closet", 0, 86, 26, FONT_HAND, "#5a4a3a", parent=g)
    return g


def gavel(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="gavel")
    tube([(0, 0), (0, -220)], "#8a5a32", 22, g, lw=7)
    shape(rrect(-90, -280, 180, 70, 16), "#6b4a2f", INK, 9, g)
    for sd in (-1, 1):
        shape(rect(sd * 70 - 10, -290, 20, 90), "#e8b83a", INK, 5, g)
    return g


def stamp(parent=None, x=0, y=0, txt="APPROVED", s=1.0, rot=-12, col="#e8302a", size=90):
    g = G(parent, x, y, s, rot, name="stamp")
    w = len(txt) * size * 0.62 + 60
    shape(rrect(-w / 2, -size * 0.75, w, size * 1.5, 18), None, col, 14, g)
    text(txt, 0, 0, size, FONT_TITLE, col, parent=g)
    return g


def trophy(parent=None, x=0, y=0, s=1.0, txt=None):
    g = G(parent, x, y, s, name="trophy")
    shape(rect(-90, -60, 180, 60), "#6b4a2f", INK, 8, g)
    shape(rect(-30, -150, 60, 90), GOLD, INK, 8, g)
    for sd in (-1, 1):
        stroke(smooth([(sd * 90, -310), (sd * 150, -300), (sd * 140, -230), (sd * 70, -200)], closed=False), INK, 26, g)
        stroke(smooth([(sd * 90, -310), (sd * 150, -300), (sd * 140, -230), (sd * 70, -200)], closed=False), GOLD, 14, g)
    shape(path("M-110,-330 L110,-330 A110,140 0 0 1 -110,-330 Z"), GOLD, INK, 9, g)
    shape(ellipse(0, -330, 110, 20), "#ffe07a", INK, 8, g)
    if txt:
        text(txt, 0, -30, 30, FONT_SANS, WHITE, parent=g)
    return g


def podium(parent=None, x=0, y=0, s=1.0, place=1, w=260):
    g = G(parent, x, y, s, name="podium")
    h = {1: 260, 2: 190, 3: 140}.get(place, 120)
    col = {1: GOLD, 2: "#c9ced6", 3: "#d9925a"}.get(place, "#b9c3cf")
    shape(rect(-w / 2, -h, w, h), col, INK, 10, g)
    if place in (1, 2, 3):
        text(str(place), 0, -h / 2, 110, FONT_TITLE, WHITE, INK, 7, g)
    return g


def magnifier(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="magnifier")
    tube([(0, 0), (0, 160)], "#8c5a2e", 26, g, lw=8)
    shape(circle(0, -90, 92), "#dff4ff", None, 0, g, alpha=0.5)
    shape(circle(0, -90, 92), None, INK, 22, g)
    stroke(smooth([(-50, -140), (-30, -160), (0, -168)], closed=False), WHITE, 10, g)
    return g


def sign(parent=None, x=0, y=0, txt="SIGN", s=1.0, rot=0, w=None, col="#f7e9c8", tcol=INK, size=64, pole=True):
    g = G(parent, x, y, s, rot, name="sign")
    w = w or max(260, len(txt) * size * 0.6 + 60)
    if pole:
        tube([(0, 0), (0, -260)], WOOD, 22, g, lw=7)
    shape(rrect(-w / 2, -260 - size * 1.6, w, size * 1.8, 16), col, INK, 9, g)
    text(txt, 0, -260 - size * 0.7, size, FONT_TITLE, tcol, parent=g)
    return g


def clipboard(parent=None, x=0, y=0, s=1.0, rot=0, lines=("",), title=None):
    g = G(parent, x, y, s, rot, name="clipboard")
    shape(rrect(-170, -230, 340, 460, 18), "#a86a35", INK, 9, g)
    shape(rect(-140, -190, 280, 390), WHITE, INK, 6, g)
    shape(rrect(-60, -250, 120, 50, 10), "#9aa3ad", INK, 7, g)
    if title:
        text(title, 0, -150, 40, FONT_TITLE, INK, parent=g)
    for k, ln in enumerate(lines):
        yy = -90 + k * 60
        shape(rect(-120, yy - 16, 30, 30), WHITE, INK, 4, g)
        text(ln, -80, yy, 36, FONT_HAND, INK, parent=g, align="LEFT")
    return g


def journal(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="journal")
    shape(rect(-170, -230, 340, 460), "#ffffff", INK, 9, g)
    shape(rect(-170, -230, 340, 90), "#2b4c8c", INK, 9, g)
    text("BMJ", 0, -186, 62, FONT_TITLE, WHITE, parent=g)
    text("Toilet hygiene", 0, -90, 34, FONT_SANS, INK, parent=g)
    text("in the classical era", 0, -50, 26, FONT_SANS_SEMI, INK, parent=g)
    text("2012", 0, 180, 40, FONT_TITLE, "#2b4c8c", parent=g)
    for k in range(4):
        stroke(line((-130, 10 + k * 36), (130, 10 + k * 36)), "#c9ced6", 8, g)
    return g


def resume(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot, name="resume")
    shape(rect(-210, -280, 420, 560), WHITE, INK, 9, g)
    text("RÉSUMÉ", 0, -220, 56, FONT_TITLE, INK, parent=g)
    shape(circle(-120, -110, 54), "#e9e2d2", INK, 6, g)
    text("Job:", -40, -130, 32, FONT_HAND, "#6b6b6b", parent=g, align="LEFT")
    text("Groom of", -40, -94, 38, FONT_TITLE, INK, parent=g, align="LEFT")
    text("the Stool", -40, -56, 38, FONT_TITLE, INK, parent=g, align="LEFT")
    for k in range(5):
        stroke(line((-170, 40 + k * 40), (170 - (k % 2) * 60, 40 + k * 40)), "#c9ced6", 8, g)
    for k in range(5):
        sparkle4(g, -120 + k * 60, 250, 20, GOLD)
    return g


def bidet(parent=None, x=0, y=0, s=1.0, spray=False):
    g = G(parent, x, y, s, name="bidet")
    shape(smooth([(-170, -300), (170, -300), (140, -150), (70, -60), (80, 0, "k"), (-80, 0, "k"), (-70, -60), (-140, -150)]), WHITE,
          INK, 10, g)
    shape(ellipse(0, -300, 200, 46), WHITE, INK, 10, g)
    shape(ellipse(0, -300, 150, 26), "#dbe8f2", INK, 8, g)
    shape(rect(140, -370, 30, 60), "#c9ced6", INK, 6, g)
    if spray:
        for k in range(5):
            stroke(smooth([(0, -300), (-40 + k * 20, -400), (-60 + k * 30, -460)], closed=False), "#7fd0f5", 7, g)
    return g


def hand_shower(parent=None, x=0, y=0, s=1.0, rot=0, spray=True):
    g = G(parent, x, y, s, rot, name="hand_shower")
    stroke(smooth([(0, 0), (-80, 80), (-40, 200)], closed=False), "#9aa3ad", 16, g)
    shape(rrect(-20, -140, 40, 150, 16), "#e9edf3", INK, 8, g)
    shape(ellipse(0, -150, 40, 18), "#c9ced6", INK, 7, g)
    if spray:
        for k in range(5):
            stroke(line((-30 + k * 15, -170), (-60 + k * 30, -280)), "#7fd0f5", 6, g)
    return g


def lota(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s, name="lota")
    shape(smooth([(-90, 0), (-110, -90), (-70, -170), (-40, -190), (40, -190), (70, -170), (110, -90), (90, 0)]), "#d9a03a", INK, 9, g)
    tube([(80, -120), (170, -180), (200, -230)], "#d9a03a", 26, g, lw=8)
    shape(ellipse(0, -190, 50, 14), "#b5802a", INK, 7, g)
    stroke(smooth([(-70, -130), (-80, -60)], closed=False), "#f2c86a", 10, g)
    return g


def jp_panel(parent=None, x=0, y=0, s=1.0):
    """absurd Japanese toilet control panel with many buttons"""
    g = G(parent, x, y, s, name="jp_panel")
    shape(rrect(-330, -220, 660, 440, 40), "#f4f6f9", INK, 10, g)
    shape(rrect(-300, -190, 600, 80, 18), "#bfe3ff", INK, 6, g)
    text("WARM  SEAT  38°C", 0, -150, 40, FONT_SANS, "#2b4c8c", parent=g)
    cols = ["#7fd0f5", "#ff7ab8", "#ffd23a", "#6cc04a", "#c9a0ff", "#ff9a5a"]
    k = 0
    for row in range(3):
        for c in range(7):
            cx, cy = -255 + c * 85, -60 + row * 86
            shape(circle(cx, cy, 32), cols[k % 6], INK, 6, g)
            k += 1
    text("?!", -255 + 6 * 85, -60 + 2 * 86, 36, FONT_TITLE, INK, parent=g)
    return g


def globe(parent=None, x=0, y=0, r=300, rot=0):
    g = G(parent, x, y, rot=rot, name="globe")
    shape(circle(0, 0, r), "#5fb6ef", INK, 12, g)
    for (cx, cy, rr, seed) in ((-0.35, -0.3, 0.32, 1), (0.25, -0.15, 0.42, 2), (0.05, 0.35, 0.25, 3), (-0.45, 0.35, 0.18, 4),
                               (0.55, 0.4, 0.14, 5)):
        shape(blob(cx * r, cy * r, rr * r, seed=seed, n=9, jit=0.3), "#7cc24c", INK, 8, g)
    shape(path(f"M{-r*0.6},{-r*0.75} A{r},{r} 0 0 1 {r*0.2},{-r*0.95}"), None, WHITE, 12, g)
    return g


def timeline_bar(parent=None, x=960, y=600, w=1700, s=1.0):
    g = G(parent, x, y, s, name="timeline")
    shape(rrect(-w / 2, -30, w, 60, 30), "#e9d8b8", INK, 9, g)
    shape(rrect(w / 2 - 14, -30, 14, 60, 4), "#e8302a", INK, 5, g)
    for k in range(7):
        xx = -w / 2 + k * w / 6
        stroke(line((xx, 30), (xx, 60)), INK, 6, g)
    return g


def portal_ring(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s, name="portal")
    cols = ["#2b4cb8", "#3f73e6", "#5fa8ff", "#8fd0ff", "#c4ecff"]
    for k in range(9):
        r = 300 - k * 30
        shape(ellipse(0, 0, r, r * 0.42, rot=0), cols[k % 5], None, 0, g)
    shape(ellipse(0, 0, 40, 18), WHITE, None, 0, g)
    shape(ellipse(0, 0, 300, 126), None, INK, 10, g)
    return g


def clover(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    stroke(smooth([(0, 0), (10, 60), (30, 100)], closed=False), "#3f8f2f", 10, g)
    for k in range(4):
        a = math.pi / 2 * k + math.pi / 4
        shape(circle(math.cos(a) * 34, math.sin(a) * 34, 32), "#4fae3a", INK, 6, g)
    return g


def coin(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    shape(circle(0, 0, 40), GOLD, INK, 7, g)
    shape(circle(0, 0, 26), None, "#c99a1a", 5, g)
    return g


def poop_emoji(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s)
    shape(smooth([(-90, 0), (-80, -40), (-50, -60), (-60, -90), (-20, -110), (-26, -140), (10, -170, "k"), (30, -130), (40, -110),
                  (70, -90), (60, -60), (90, -40), (90, 0)]), "#8a5a32", INK, 8, g)
    return g


def splash(parent=None, x=0, y=0, s=1.0, col="#7fd0f5"):
    g = G(parent, x, y, s, name="splash")
    for k in range(7):
        a = math.radians(-160 + k * 23)
        shape(smooth([(math.cos(a) * 40, math.sin(a) * 40), (math.cos(a) * 150 - 12, math.sin(a) * 150), (math.cos(a) * 170, math.sin(a) * 170, "k"),
                      (math.cos(a) * 150 + 12, math.sin(a) * 150)]), col, INK, 5, g)
    shape(ellipse(0, 0, 120, 30), col, INK, 6, g)
    return g
