"""Props for the v2 toilet-paper video (pilot minute).  Origins noted per prop; all take (parent, x, y, s, ...).
Animated props return extra handles (wing frames, a door panel, a lever) for the shot to key."""
import math
import random
from .core import *
from .hosts import blob, tube
from .acting import wiggle

INK = "#111111"
WHITE = "#ffffff"
CARD = "#c79a62"
CARD_D = "#9b7240"
STONE = "#a9adb8"
STONE_D = "#80848f"


def G(parent, x, y, s=1.0, rot=0, name=None):
    return group(parent, x, y, rot=rot, s=s, name=name)


def frames_switch(frames, f0, f1, every=2, start=0):
    """cycle visibility through a list of groups between absolute frames f0..f1, then keep the first"""
    sw = switch("0")
    for i, fr in enumerate(frames):
        sw.add(str(i), fr)
    k = start
    for f in range(int(f0), int(f1), every):
        sw.at(f, str(k % len(frames)))
        k += 1
    sw.at(int(f1), "0")
    return sw


# ------------------------------------------------------------------ bathroom
def tube_end(parent=None, x=0, y=0, s=1.0, rot=0):
    """empty cardboard tube seen end-on: a perfect zero.  origin = centre"""
    g = G(parent, x, y, s, rot, name="tube_end")
    shape(circle(0, 0, 100), CARD, INK, 10, g)
    shape(circle(0, 0, 76), "#3b2a1a", INK, 7, g)
    shape(circle(-12, 10, 60), "#2a1d12", None, 0, g)
    stroke(smooth([(-60, -66), (-20, -90), (40, -86)], closed=False), "#e2bb84", 9, g)
    stroke(smooth([(30, 80), (70, 52)], closed=False), CARD_D, 7, g)
    return g


def tube_side(parent=None, x=0, y=0, s=1.0, rot=0):
    """empty tube lying sideways, origin = centre"""
    g = G(parent, x, y, s, rot, name="tube_side")
    shape(rrect(-110, -46, 220, 92, 10), CARD, INK, 9, g)
    for k in (-60, -10, 40):
        stroke(line((k, -46), (k + 34, 46)), CARD_D, 5, g)
    shape(ellipse(110, 0, 18, 46), "#3b2a1a", INK, 7, g)
    return g


def tile_chunk(parent, x, y, s=1.0, seed=1, col="#cdeee6"):
    rnd = random.Random(seed)
    g = G(parent, x, y, s, rnd.uniform(0, 90))
    shape(poly([(rnd.uniform(-40, -20), rnd.uniform(-40, -20)), (rnd.uniform(20, 40), rnd.uniform(-40, -10)),
                (rnd.uniform(20, 46), rnd.uniform(20, 40)), (rnd.uniform(-30, -10), rnd.uniform(20, 40))]), col, INK, 6, g)
    return g


def toilet2(parent=None, x=0, y=0, s=1.0):
    """toilet with a separate flush lever (returns (group, lever)); origin = floor centre, seat at y=-360"""
    g = G(parent, x, y, s, name="toilet2")
    shape(rrect(-150, -600, 300, 230, 26), WHITE, INK, 12, g)
    shape(rrect(-166, -620, 332, 40, 14), WHITE, INK, 12, g)
    stroke(smooth([(-120, -560), (-110, -420)], closed=False), "#e6edf3", 14, g)
    lever = G(g, 112, -552)
    shape(rrect(-10, -10, 74, 22, 10), "#c9ced6", INK, 6, lever)
    shape(circle(0, 0, 14), "#aab2bd", INK, 5, lever)
    shape(smooth([(-150, -360), (150, -360), (120, -210), (60, -120), (70, 0, "k"), (-70, 0, "k"), (-60, -120),
                  (-120, -210)]), WHITE, INK, 12, g)
    shape(ellipse(0, -360, 200, 46), WHITE, INK, 12, g)
    shape(ellipse(0, -360, 150, 28), "#cfe6f5", INK, 8, g)
    stroke(smooth([(-100, -300), (-60, -200)], closed=False), "#e6edf3", 14, g)
    return g, lever


def bowl_front(parent=None, x=0, y=0, s=1.0):
    """front lip of the seat, drawn OVER a sitting character so they sit IN the seat"""
    g = G(parent, x, y, s)
    shape(path("M-200,-360 A200,46 0 0 0 200,-360 L186,-344 A186,40 0 0 1 -186,-344 Z"), WHITE, INK, 10, g)
    return g


def bowl_top(parent=None, x=0, y=0, s=1.0):
    """toilet seen from above: seat, water and a spinnable swirl (returns (group, swirl))"""
    g = G(parent, x, y, s, name="bowl_top")
    shape(ellipse(0, 0, 520, 600), WHITE, INK, 14, g)
    shape(ellipse(0, 20, 400, 470), "#e9eef3", INK, 10, g)
    shape(ellipse(0, 40, 320, 380), Grad([(0, "#1d5fa8"), (0.6, "#4fa7e6"), (1, "#9fd6f7")], (0, 40), radial=True, r=380),
          INK, 8, g)
    sw = G(g, 0, 40)
    for k in range(6):
        a0 = k * 60
        pts = [(math.cos(math.radians(a0 + j * 28)) * (30 + j * 52), math.sin(math.radians(a0 + j * 28)) * (30 + j * 52) * 1.15)
               for j in range(7)]
        stroke(smooth(pts, closed=False), WHITE, 16 - k % 2 * 6, sw, alpha=0.75)
    shape(circle(0, 0, 46), "#0c2f5c", None, 0, sw)
    return g, sw


def lamp_cling_point():
    return (900, 150)


# ------------------------------------------------------------------ stone & signs
def slab(parent=None, x=0, y=0, w=600, h=220, s=1.0, rot=0, col=STONE, seed=2):
    """rough stone slab, origin = centre"""
    rnd = random.Random(seed)
    g = G(parent, x, y, s, rot, name="slab")
    pts = []
    for (px, py) in ((-w / 2, -h / 2), (0, -h / 2 - 6), (w / 2, -h / 2), (w / 2 + 6, 0), (w / 2, h / 2), (0, h / 2 + 6),
                     (-w / 2, h / 2), (-w / 2 - 6, 0)):
        pts.append((px + rnd.uniform(-10, 10), py + rnd.uniform(-8, 8)))
    shape(smooth(pts), col, INK, 11, g)
    shape(smooth([(-w / 2 + 24, -h / 2 + 18), (w / 2 - 30, -h / 2 + 14), (w / 2 - 50, -h / 2 + 36), (-w / 2 + 40, -h / 2 + 40)]),
          mix(col, WHITE, 0.3), None, 0, g)
    for k in range(3):
        cx = rnd.uniform(-w / 2 + 40, w / 2 - 40)
        stroke(smooth([(cx, h / 2 - 4), (cx + 14, h / 2 - 30), (cx + 4, h / 2 - 54)], closed=False), STONE_D, 5, g)
    return g


def carved(parent, txt, x, y, size, col="#4a4d57", fnt=FONT_TITLE):
    """carved-in-stone text: dark letters with a light lower edge"""
    text(txt, x + 3, y + 4, size, fnt, "#c9ccd4", parent=parent)
    return text(txt, x, y, size, fnt, col, parent=parent)


def name_slab(parent=None, x=0, y=0, s=1.0, rot=0, name="GRUG"):
    g = slab(parent, x, y, 420, 300, s, rot, seed=5)
    shape(rrect(-190, -136, 380, 92, 14), "#e8302a", INK, 7, g)
    text("HELLO", 0, -98, 64, FONT_TITLE, WHITE, parent=g)
    text("MY NAME IS", 0, -58, 26, FONT_SANS, WHITE, parent=g)
    carved(g, name, 0, 50, 128)
    return g


def pedestal(parent=None, x=0, y=0, s=1.0, rope=True):
    """museum pedestal (origin = floor centre, top at y=-420) + velvet rope"""
    g = G(parent, x, y, s, name="pedestal")
    shape(rrect(-170, -30, 340, 30, 6), "#e9e2d2", INK, 9, g)
    shape(rect(-130, -400, 260, 372), Grad([(0, "#fbf7ee"), (1, "#e3d9c3")], (-130, 0), (130, 0)), INK, 9, g)
    for k in (-80, -40, 0, 40, 80):
        stroke(line((k, -380), (k, -40)), "#e6dcc6", 7, g)
    shape(rrect(-170, -430, 340, 34, 6), "#e9e2d2", INK, 9, g)
    if rope:
        for sd in (-1, 1):
            shape(rrect(sd * 380 - 12, -230, 24, 230, 6), "#e0a526", INK, 6, g)
            shape(circle(sd * 380, -236, 22), "#e0a526", INK, 6, g)
        stroke(smooth([(-380, -210), (-200, -130), (0, -110), (200, -130), (380, -210)], closed=False), INK, 30, g)
        stroke(smooth([(-380, -210), (-200, -130), (0, -110), (200, -130), (380, -210)], closed=False), "#b0203a", 20, g)
    return g


def spotlight(parent=None, x=960, y=-100, bottom=900, half=260, top_half=60, alpha=0.32):
    g = G(parent, 0, 0)
    shape(poly([(x - top_half, y), (x + top_half, y), (x + half, bottom), (x - half, bottom)]),
          Grad([(0, "#fff6c8", alpha), (1, "#fff6c8", alpha * 0.6)], (0, y), (0, bottom)), None, 0, g)
    shape(ellipse(x, bottom, half, 40), "#fff6c8", None, 0, g, alpha=alpha + 0.1)
    return g


def time_bar(parent=None, x=0, y=0, w=1700, h=120, s=1.0):
    """300,000-year stone bar with cave paintings; the 'toilet paper era' is a white sliver at the right end.
    origin = left end, vertical centre.  returns (group, sliver_x)"""
    g = G(parent, x, y, s, name="time_bar")
    shape(rrect(0, -h / 2, w, h, 22), Grad([(0, "#b08a62"), (0.6, "#c9a77e"), (1, "#d9c2a0")], (0, 0), (w, 0)), INK, 10, g)
    rnd = random.Random(8)
    for k in range(9):
        cx = 90 + k * (w - 200) / 8
        c = "#7a3b22"
        if k % 3 == 0:          # little mammoth
            shape(ellipse(cx, 0, 34, 20), c, None, 0, g)
            stroke(line((cx - 20, 14), (cx - 22, 34)), c, 7, g)
            stroke(line((cx + 18, 14), (cx + 20, 34)), c, 7, g)
            stroke(smooth([(cx + 30, -6), (cx + 46, 10), (cx + 42, 26)], closed=False), c, 6, g)
        elif k % 3 == 1:        # stick hunter
            shape(circle(cx, -26, 9), c, None, 0, g)
            stroke(line((cx, -16), (cx, 14)), c, 6, g)
            stroke(line((cx, 14), (cx - 12, 36)), c, 6, g)
            stroke(line((cx, 14), (cx + 12, 36)), c, 6, g)
            stroke(line((cx - 18, -10), (cx + 30, -24)), c, 5, g)
        else:                   # hand print
            shape(circle(cx, 6, 14), c, None, 0, g, alpha=0.8)
            for a in (-40, -15, 10, 35):
                stroke(line((cx, 6), (cx + math.sin(math.radians(a)) * 30, -22)), c, 6, g, alpha=0.8)
    sx = w - 3
    shape(rect(sx - 2.5, -h / 2 + 6, 5, h - 12), WHITE, None, 0, g)
    return g, sx


# ------------------------------------------------------------------ Stone Age
def bush(parent=None, x=0, y=0, s=1.0, snow=True, seed=2):
    """round shrub, origin = ground centre"""
    g = G(parent, x, y, s, name="bush")
    rnd = random.Random(seed)
    for (cx, cy, r) in ((-120, -80, 100), (0, -130, 130), (120, -84, 104), (-60, -40, 90), (70, -40, 90)):
        shape(circle(cx, cy, r), "#3f8a3a", INK, 10, g)
    for (cx, cy, r) in ((-120, -80, 92), (0, -130, 122), (120, -84, 96), (-60, -40, 82), (70, -40, 82)):
        shape(circle(cx, cy, r), "#3f8a3a", None, 0, g)
    for k in range(10):
        cx, cy = rnd.uniform(-170, 170), rnd.uniform(-220, -30)
        shape(ellipse(cx, cy, 16, 9, rot=rnd.uniform(-40, 40)), "#5bab4c", None, 0, g)
    if snow:
        for (cx, cy, w_) in ((-120, -170, 70), (0, -250, 96), (120, -178, 74)):
            shape(smooth([(cx - w_, cy + 16), (cx - w_ * 0.6, cy - 10), (cx, cy - 18), (cx + w_ * 0.6, cy - 10),
                          (cx + w_, cy + 16), (cx + w_ * 0.4, cy + 30), (cx, cy + 20), (cx - w_ * 0.4, cy + 30)]),
                  WHITE, INK, 6, g)
    return g


def pinecone(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(ellipse(0, 0, 34, 52), "#8a5a33", INK, 6, g)
    for k in range(4):
        yy = -36 + k * 22
        stroke(smooth([(-28, yy), (0, yy + 12), (28, yy)], closed=False), "#5d3a1f", 5, g)
    return g


def evidence_bag(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(rrect(-90, -110, 180, 220, 12), "#eaf4fb", INK, 7, g, alpha=0.6)
    shape(rect(-90, -110, 180, 26), "#e8302a", INK, 5, g)
    text("EVIDENCE", 0, -97, 22, FONT_SANS, WHITE, parent=g)
    return g


def brush(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(rrect(-10, -120, 20, 120, 8), "#a86a35", INK, 6, g)
    shape(smooth([(-26, 0, "k"), (26, 0, "k"), (34, 60), (-34, 60)]), "#f2d27a", INK, 6, g)
    for k in (-16, 0, 16):
        stroke(line((k, 10), (k * 1.3, 56)), "#c9a24a", 4, g)
    return g


def fossil_bits(parent):
    """strata decorations for the dig pit"""
    shape(ellipse(1500, 960, 70, 30), "#e8dcc0", INK, 6, parent)
    stroke(smooth([(1460, 960), (1500, 940), (1540, 962)], closed=False), "#bba98a", 5, parent)
    g = G(parent, 320, 1000)
    for k in range(5):
        stroke(smooth([(math.cos(a / 3) * a, math.sin(a / 3) * a) for a in range(4 + k * 6, 10 + k * 6)], closed=False),
               "#bba98a", 6, g)
    shape(circle(0, 0, 44), None, "#8a7a5a", 6, g)
    return g


def pine2_simple(parent, x, y, s):
    from .sets2 import pine2
    return pine2(parent, x, y, s, col="#78a3a6", ink="#7f9db3", lw=4)


# ------------------------------------------------------------------ news desk
def lower_third(parent=None, title="BREAKING NEWS", ticker="GRUG STILL HAS NO TOILET PAPER  +++  "):
    g = G(parent, 0, 0, name="lower3")
    shape(rect(-100, 820, 1300, 110), "#d32f2f", INK, 8, g)
    text(title, 80, 875, 78, FONT_TITLE, WHITE, align="LEFT", parent=g)
    shape(rect(-100, 930, 2200, 70), "#111111", None, 0, g)
    tk = text(ticker * 3, 40, 965, 40, FONT_SANS, "#ffe066", align="LEFT", parent=g)
    return g, tk


def platter(parent=None, x=0, y=0, s=1.0):
    """infomercial turntable (origin = floor centre, top at -230)"""
    g = G(parent, x, y, s, name="platter")
    shape(rrect(-90, -200, 180, 200, 10), "#3a3f5c", INK, 9, g)
    shape(ellipse(0, -210, 230, 46), "#e8302a", INK, 10, g)
    shape(ellipse(0, -224, 210, 38), "#ff6b6b", INK, 7, g)
    return g


def lightning_bolt(parent, x, y, s=1.0, rot=0, col="#ffe066"):
    g = G(parent, x, y, s, rot)
    shape(poly([(-20, -80), (30, -80), (6, -20), (40, -20), (-30, 90), (-6, 10), (-40, 10)]), col, INK, 6, g)
    return g


from .props3 import *  # noqa: E402,F401,F403  (detailed redraws override the v1 props)
