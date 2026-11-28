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


def moth(parent=None, x=0, y=0, s=1.0, rot=0):
    """returns (group, [wing frames]) - flap with frames_switch"""
    g = G(parent, x, y, s, rot, name="moth")
    frames = []
    for up in (True, False):
        w = group(g)
        for sd in (-1, 1):
            if up:
                shape(smooth([(sd * 6, -6), (sd * 70, -70), (sd * 96, -30), (sd * 60, 10)]), "#c8b99a", INK, 6, w)
                shape(circle(sd * 62, -34, 10), "#9a8a6a", None, 0, w)
            else:
                shape(smooth([(sd * 6, 0), (sd * 86, 20), (sd * 70, 60), (sd * 20, 30)]), "#c8b99a", INK, 6, w)
                shape(circle(sd * 54, 32, 9), "#9a8a6a", None, 0, w)
        frames.append(w)
    shape(ellipse(0, 6, 16, 40), "#8c7b5c", INK, 6, g)
    for sd in (-1, 1):
        stroke(smooth([(sd * 6, -30), (sd * 22, -62), (sd * 40, -70)], closed=False), INK, 4, g)
        shape(circle(sd * 8, -22, 5), WHITE, None, 0, g)
        shape(circle(sd * 8, -22, 2.5), INK, None, 0, g)
    return g, frames


def wall_hole(parent=None, x=0, y=0, s=1.0, seed=3):
    """jagged hole knocked through a tiled wall (origin = centre of the hole)"""
    rnd = random.Random(seed)
    g = G(parent, x, y, s, name="hole")
    pts = []
    n = 16
    for k in range(n):
        a = 2 * math.pi * k / n
        r = rnd.uniform(240, 330) if k % 2 == 0 else rnd.uniform(170, 230)
        pts.append((math.cos(a) * r * 0.85, math.sin(a) * r, "k"))
    shape(smooth(pts), "#3a2d3f", INK, 12, g)
    shape(smooth([(p[0] * 0.8, p[1] * 0.8, "k") for p in pts]), "#2a1f2b", None, 0, g)
    for k in range(7):
        a = rnd.uniform(0, 2 * math.pi)
        r0 = 300
        stroke(smooth([(math.cos(a) * r0, math.sin(a) * r0), (math.cos(a + 0.1) * (r0 + 60), math.sin(a + 0.1) * (r0 + 60)),
                       (math.cos(a - 0.05) * (r0 + 120), math.sin(a - 0.05) * (r0 + 120))], closed=False), INK, 6, g)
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
def bat(parent=None, x=0, y=0, s=1.0):
    """returns (group, [wing frames])"""
    g = G(parent, x, y, s, name="bat")
    frames = []
    for up in (True, False):
        w = group(g)
        for sd in (-1, 1):
            if up:
                shape(poly([(sd * 20, -4), (sd * 70, -90), (sd * 120, -70), (sd * 110, -40), (sd * 90, -30),
                            (sd * 70, -10), (sd * 40, 6)]), "#4b3a63", INK, 6, w)
            else:
                shape(poly([(sd * 20, 0), (sd * 110, 20), (sd * 120, 60), (sd * 90, 50), (sd * 70, 66), (sd * 50, 40),
                            (sd * 30, 20)]), "#4b3a63", INK, 6, w)
        frames.append(w)
    shape(ellipse(0, 0, 34, 40), "#5c4878", INK, 6, g)
    for sd in (-1, 1):
        shape(poly([(sd * 10, -30), (sd * 26, -62), (sd * 30, -26)]), "#5c4878", INK, 5, g)
        shape(circle(sd * 12, -8, 8), "#ffe066", INK, 3, g)
        shape(circle(sd * 12, -8, 3), INK, None, 0, g)
    shape(poly([(-8, 12), (-3, 22), (2, 12)]), WHITE, None, 0, g)
    shape(poly([(3, 12), (8, 22), (12, 12)]), WHITE, None, 0, g)
    return g, frames


def rock_niche(parent=None, x=0, y=0, s=1.0):
    """dark hole in a rock face (origin = centre)"""
    g = G(parent, x, y, s)
    shape(blob(0, 0, 130, seed=6, n=9, jit=0.12), "#6d6f80", INK, 10, g)
    shape(blob(0, 8, 96, seed=7, n=9, jit=0.12), "#1e1622", INK, 7, g)
    return g


def hanging_snake(parent=None, x=0, top=0, length=420, s=1.0):
    """a 'vine' that is really a snake's tail; returns (group, head) - head starts tucked above the top"""
    g = G(parent, x, top, s, name="hsnake")
    pts = [(0, -60), (-14, length * 0.3), (12, length * 0.6), (0, length)]
    tube(pts, "#5fae3c", 34, g, lw=7)
    for k in range(7):
        yy = length * (k + 0.5) / 7
        stroke(line((-12, yy), (12, yy + 10)), "#3f8a2a", 6, g)
    shape(poly([(-10, length - 4), (10, length - 4), (0, length + 40)]), "#5fae3c", INK, 6, g)
    head = G(g, 0, -80)
    shape(ellipse(0, 0, 66, 46), "#6cc04a", INK, 8, head)
    shape(ellipse(0, 22, 40, 16), "#e8f5c8", None, 0, head)
    for sd in (-1, 1):
        shape(circle(sd * 26, -10, 15), "#ffe066", INK, 5, head)
        shape(ellipse(sd * 26, -10, 4, 11), INK, None, 0, head)
        stroke(line((sd * 46, -30), (sd * 14, -20)), INK, 7, head)
    stroke(smooth([(0, 40), (0, 76), (-12, 92)], closed=False), "#e8302a", 6, head)
    stroke(line((0, 76), (12, 92)), "#e8302a", 6, head)
    return g, head


def lone_door(parent=None, x=0, y=0, s=1.0):
    """a door standing alone in the snow.  returns (group, panel); panel pivots at its bottom-right corner
    (rotate +90 to fall flat to the right).  origin = floor centre"""
    g = G(parent, x, y, s, name="door")
    panel = G(g, 110, 0)
    shape(rrect(-220, -520, 220, 520, 8), "#a86a35", INK, 10, panel)
    for (yy, hh) in ((-490, 200), (-260, 220)):
        shape(rrect(-196, yy, 172, hh, 6), "#8a5528", INK, 6, panel)
    shape(circle(-180, -260, 13), "#ffd23a", INK, 5, panel)
    shape(smooth([(-230, -520), (-110, -548), (10, -520), (-110, -510)]), WHITE, INK, 6, panel)
    return g, panel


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


def squirrel(parent=None, x=0, y=0, s=1.0, mood="angry", flip=False):
    """origin = feet; held by the tail at about (-110, -230)"""
    g = G(parent, x, y, (-s if flip else s, s), name="squirrel")
    C, C2 = "#b8662e", "#e8a25a"
    shape(smooth([(-30, -40), (-120, -80), (-150, -200), (-90, -270), (-20, -230), (-60, -170), (-40, -110)]), C, INK, 8, g)
    stroke(smooth([(-110, -110), (-120, -190), (-80, -240)], closed=False), C2, 10, g)
    shape(ellipse(0, -60, 52, 66), C, INK, 8, g)
    shape(ellipse(8, -50, 28, 42), C2, None, 0, g)
    shape(circle(20, -148, 46), C, INK, 8, g)
    for sd in (-1, 1):
        shape(poly([(20 + sd * 22, -180), (20 + sd * 34, -222), (20 + sd * 40, -176)]), C, INK, 6, g)
    shape(circle(4, -152, 13), WHITE, INK, 4, g)
    shape(circle(38, -152, 13), WHITE, INK, 4, g)
    shape(circle(7, -150, 5), INK, None, 0, g)
    shape(circle(35, -150, 5), INK, None, 0, g)
    if mood == "angry":
        stroke(line((-10, -176), (14, -164)), INK, 6, g)
        stroke(line((52, -176), (28, -164)), INK, 6, g)
        shape(rrect(10, -128, 22, 16, 3), WHITE, INK, 4, g)
    else:
        shape(circle(21, -128, 6), INK, None, 0, g)
    shape(circle(62, -140, 8), "#3b2416", None, 0, g)
    for sd in (-1, 1):
        stroke(line((sd * 20 + 6, -10), (sd * 26 + 6, 0)), INK, 8, g)
    return g


def pinecone(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(ellipse(0, 0, 34, 52), "#8a5a33", INK, 6, g)
    for k in range(4):
        yy = -36 + k * 22
        stroke(smooth([(-28, yy), (0, yy + 12), (28, yy)], closed=False), "#5d3a1f", 5, g)
    return g


def ice_block(parent=None, x=0, y=0, w=320, h=560, s=1.0):
    """translucent ice block, origin = bottom centre"""
    g = G(parent, x, y, s, name="ice")
    shape(rrect(-w / 2, -h, w, h, 30), "#bfeaff", INK, 10, g, alpha=0.55)
    shape(rrect(-w / 2 + 20, -h + 20, w * 0.24, h - 60, 16), WHITE, None, 0, g, alpha=0.45)
    for (a, b) in (((w * 0.2, -h * 0.8), (w * 0.34, -h * 0.6)), ((-w * 0.1, -h * 0.3), (w * 0.12, -h * 0.18))):
        stroke(line(a, b), WHITE, 7, g, alpha=0.9)
    shape(smooth([(-w / 2 - 10, -h + 10), (-w / 4, -h - 30), (w / 4, -h - 24), (w / 2 + 10, -h + 10), (0, -h + 4)]), WHITE,
          INK, 6, g)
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


def dig_site(parent=None):
    """earth cross-section with a pit (pit floor at y=900 between x 640..1280)"""
    g = G(parent, 0, 0, name="dig")
    shape(rect(-600, -600, 3120, 1100), Grad([(0, "#9fd3f5"), (1, "#e6f4fb")], (0, -200), (0, 500)), None, 0, g)
    for k in range(6):
        pine2_simple(g, 120 + k * 360, 470, 0.5)
    layers = [(500, "#f4f8fb"), (560, "#9a6b43"), (700, "#87593a"), (840, "#734a30"), (980, "#5f3c27")]
    for i, (yy, c) in enumerate(layers):
        shape(smooth([(-600, yy), (400, yy + (i % 2) * 14 - 7), (1200, yy - 10), (2600, yy + 8), (2600, 1800), (-600, 1800)]),
              c, INK if i < 2 else None, 8, g)
    rnd = random.Random(5)
    for k in range(40):
        shape(circle(rnd.uniform(-400, 2300), rnd.uniform(580, 1080), rnd.uniform(4, 10)), "#4f3220", None, 0, g, alpha=0.6)
    shape(smooth([(620, 520, "k"), (1300, 520, "k"), (1280, 900, "k"), (640, 900, "k")]), "#4a2f1f", INK, 9, g)
    shape(rect(640, 900, 640, 40), "#6b4a33", None, 0, g)
    fossil_bits(g)
    shape(blob(1700, 760, 60, seed=3, n=8, jit=0.15), "#8a8d99", INK, 6, g)
    for (px, py) in ((560, 470), (1340, 470)):
        stroke(line((px, py), (px, 540)), "#7a4721", 10, g)
    stroke(line((560, 480), (1340, 480)), "#ffd23a", 8, g)
    for k in range(8):
        stroke(line((620 + k * 90, 472), (650 + k * 90, 488)), INK, 7, g)
    return g


def pine2_simple(parent, x, y, s):
    from .sets2 import pine2
    return pine2(parent, x, y, s, col="#78a3a6", ink="#7f9db3", lw=4)


# ------------------------------------------------------------------ news desk
def news_desk(parent=None, x=960, y=1080, s=1.0):
    g = G(parent, x, y, s, name="desk")
    shape(smooth([(-560, 0, "k"), (-520, -330, "k"), (520, -330, "k"), (560, 0, "k")]), "#9a9cab", INK, 12, g)
    shape(rect(-540, -330, 1080, 40), "#b3b5c2", INK, 9, g)
    s1 = slab(g, 0, -170, 520, 150, 1.0, 0, col="#c6c8d2", seed=9)
    carved(s1, "CAVE NEWS", 0, 0, 92, "#3e4250")
    return g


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
