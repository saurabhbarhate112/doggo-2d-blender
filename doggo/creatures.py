"""Creatures in the channel's cartoon style: bold black outlines (~8-12 px), flat saturated fills,
one lighter highlight shape per body part, occasional coloured 'glow rim' around the outline.

Every creature is a class with .root (group) and named sub-groups for animation.  Local origin is at the
ground contact point under the body unless stated otherwise.
"""
from .core import *

INK = "#111111"
# mantis shrimp palette
M_GREEN, M_GREEN_L, M_GREEN_D = "#12c595", "#3fe0b0", "#0b8f88"
M_NAVY, M_BLUE, M_BLUE_L, M_SPOT = "#24398c", "#1a8cff", "#46a9ff", "#0d1fa6"
M_RIM, M_RED, M_RED_L, M_LEG = "#ff2b6e", "#f0234f", "#ff9fb3", "#a8113c"
M_EYE, M_EYE_S = "#ff9bd8", "#e66cc0"


def rimmed(geom, fill, parent, rim=M_RIM, w=9, rw=24):
    """outline + coloured outer rim (the mantis 'fuzzy' glow edge)"""
    g = group(parent)
    shape(geom, None, rim, rw, g)
    shape(geom, fill, INK, w, g)
    return g


def leg_spike(p0, p1, parent, w0=16, fill=M_LEG, bend=0.15):
    """tapered black-outlined spike (crustacean leg)"""
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    nx, ny = -dy, dx
    L = math.hypot(dx, dy) or 1
    c = (mx + nx * bend, my + ny * bend)
    ox, oy = nx / L * w0 / 2, ny / L * w0 / 2
    g = smooth([(p0[0] + ox, p0[1] + oy), (c[0] + ox * 0.6, c[1] + oy * 0.6), (p1[0], p1[1], "k"),
                (c[0] - ox * 0.6, c[1] - oy * 0.6), (p0[0] - ox, p0[1] - oy)])
    return shape(g, fill, INK, 6, parent)


# ============================================================== MANTIS SHRIMP
class MantisFront:
    """3/4 front view (as in 'Challenger 1').  ~700 wide, ~560 tall.  origin: ground centre."""

    def __init__(self, parent=None, x=960, y=900, s=1.0, flip=False, angry=True):
        self.root = group(parent, x, y, s=(-s if flip else s, s), name="mantis")
        r = self.root
        # tail fan (behind, bottom right)
        self.tail = group(r)
        for i in range(6):
            cx, cy = 60 + i * 52, -40 - i * 13
            gg = circle(cx, cy, 42)
            shape(gg, None, M_RIM, 26, self.tail)
        for i in range(6):
            cx, cy = 60 + i * 52, -40 - i * 13
            shape(circle(cx, cy, 42), M_BLUE, INK, 8, self.tail)
            shape(circle(cx + 4, cy + 4, 26), M_BLUE_L, None, 0, self.tail)
            shape(circle(cx + 6, cy + 6, 15), M_SPOT, None, 0, self.tail)
        # abdomen dome
        self.abd = group(r)
        dome = smooth([(-60, -90), (-10, -250), (130, -320), (280, -270), (360, -150), (350, -60), (200, -40), (40, -50)])
        shape(dome, M_GREEN_D, INK, 10, self.abd)
        for i, (a, b) in enumerate([((20, -275), (60, -55)), ((110, -315), (150, -48)), ((195, -305), (230, -45)),
                                    ((270, -265), (295, -52))]):
            shape(smooth([(a[0] - 26, a[1] + 10), (a[0] + 26, a[1] - 4), (b[0] + 22, b[1] - 40), (b[0] - 18, b[1] - 30)]),
                  M_GREEN, None, 0, self.abd)
            stroke(smooth([a, ((a[0] + b[0]) / 2 + 25, (a[1] + b[1]) / 2), b], closed=False), INK, 9, self.abd)
        shape(dome, None, INK, 10, self.abd)
        # legs (red spikes) under body
        self.legs = group(r)
        for i, (p0, p1) in enumerate([((-120, -120), (-190, 0)), ((-90, -120), (-130, 10)), ((-60, -110), (-70, 15)),
                                      ((-20, -110), (-5, 18)), ((10, -110), (40, 12)), ((40, -100), (90, 0)),
                                      ((-150, -140), (-240, -30))]):
            leg_spike(p0, p1, self.legs, 22)
        # torso (navy)
        self.body = group(r)
        shape(smooth([(-140, -370), (-30, -400), (60, -360), (80, -200), (40, -90), (-60, -70), (-150, -110), (-180, -240)]),
              M_NAVY, INK, 10, self.body)
        # raptorial 'wings' (green leaves with pink fuzzy rim)
        self.wings = group(r)
        lw = smooth([(-70, -365), (-150, -300), (-230, -190), (-240, -120), (-200, -90), (-140, -140), (-90, -250)])
        rw = smooth([(-10, -370), (60, -330), (110, -240), (120, -130), (90, -110), (40, -170), (0, -280)])
        for gm in (lw, rw):
            shape(gm, None, M_RIM, 30, self.wings)
            shape(gm, M_GREEN, INK, 9, self.wings)
        shape(ellipse(-195, -150, 34, 40, 20), M_GREEN_D, None, 0, self.wings)
        shape(ellipse(85, -165, 30, 40, -15), M_GREEN_D, None, 0, self.wings)
        # folded clubs (boxing gloves)
        self.clubs = group(r)
        for cx in (-105, -25):
            shape(smooth([(cx - 40, -300), (cx + 30, -305), (cx + 45, -240), (cx + 40, -170), (cx - 10, -140),
                          (cx - 50, -180), (cx - 50, -250)]), M_RED, INK, 9, self.clubs)
            for k in range(3):
                yy = -280 + k * 42
                stroke(smooth([(cx - 38, yy + 10), (cx, yy - 6), (cx + 36, yy + 6)], closed=False), M_RED_L, 12, self.clubs, caps=True)
            shape(circle(cx - 8, -150, 34), M_RED, INK, 9, self.clubs)
        # antennules
        self.ant = group(r, -45, -420)
        for sgn in (-1, 1):
            pts = [(0, 0), (sgn * 90, 25), (sgn * 175, 50)]
            stroke(smooth(pts, closed=False), INK, 22, self.ant)
            stroke(smooth(pts, closed=False), M_RIM, 10, self.ant)
            for dy in (-12, 12):
                fp = [(sgn * 165, 48), (sgn * 215, 48 + dy)]
                stroke(line(*fp), INK, 18, self.ant)
                stroke(line(*fp), M_RIM, 7, self.ant)
        # head + eyes
        self.head = group(r, -45, -420)
        shape(smooth([(-38, -40), (38, -40), (20, 10), (0, 30, "k"), (-20, 10)]), M_BLUE, INK, 9, self.head)
        self.eyes = []
        for sgn in (-1, 1):
            e = group(self.head, sgn * 52, -62)
            shape(circle(0, 0, 40), M_BLUE, INK, 9, e)
            shape(circle(sgn * 2, -2, 31), M_EYE, None, 0, e)
            for k in (-12, 4, 18):
                stroke(line((k - 14, -22), (k + 10, 20)), M_EYE_S, 6, e, caps=True)
            if angry:
                stroke(line((-28, -24 + (sgn * -6)), (28, -24 + sgn * 6)), INK, 8, e)
            self.eyes.append(e)


class MantisSide:
    """Side profile facing RIGHT (burrow / strike scenes).  ~900 long. origin: ground under the legs."""

    def __init__(self, parent=None, x=960, y=900, s=1.0, flip=False, clubs=True):
        self.root = group(parent, x, y, s=(-s if flip else s, s), name="mantis_side")
        r = self.root
        # tail lobes
        self.tail = group(r)
        lobes = []
        for i in range(6):
            bx = -430 + i * 62
            lobes.append(smooth([(bx + 20, -120), (bx + 60, -110), (bx + 40, -10), (bx, 0), (bx - 22, -30)]))
        for gm in lobes:
            shape(gm, None, M_RIM, 26, self.tail)
        for i, gm in enumerate(lobes):
            bx = -430 + i * 62
            shape(gm, M_BLUE_L, INK, 8, self.tail)
            shape(circle(bx + 6, -36, 22), M_BLUE, None, 0, self.tail)
            shape(circle(bx + 6, -36, 13), M_SPOT, None, 0, self.tail)
        # legs
        self.legs = group(r)
        for i in range(8):
            x0 = 20 + i * 30
            leg_spike((x0, -120), (x0 + (i % 3 - 1) * 20, 15 - (i % 2) * 20), self.legs, 24, bend=0.08)
        # abdomen
        self.abd = group(r)
        body = smooth([(-450, -70), (-380, -150), (-150, -200), (100, -250), (230, -270), (250, -160), (120, -110),
                       (-150, -70), (-420, -40)])
        shape(body, M_GREEN_D, INK, 10, self.abd)
        segx = [-390, -300, -200, -100, 0, 100, 190]
        for a, b in zip(segx[:-1], segx[1:]):
            shape(smooth([(a + 18, -150 - (a + 450) * 0.17), (b - 12, -160 - (b + 450) * 0.17), (b - 10, -110 - (b + 450) * 0.05),
                          (a + 20, -105 - (a + 450) * 0.05)]), M_GREEN, None, 0, self.abd)
        for sx in segx[1:-1]:
            stroke(smooth([(sx, -165 - (sx + 450) * 0.17), (sx + 12, -120 - (sx + 450) * 0.1), (sx + 4, -75 - (sx + 450) * 0.05)],
                          closed=False), INK, 9, self.abd)
        shape(body, None, INK, 10, self.abd)
        # thorax / head
        self.head = group(r)
        shape(smooth([(170, -250), (280, -420), (330, -430), (330, -300), (290, -170), (220, -140)]), M_NAVY, INK, 9, self.head)
        wing = smooth([(160, -140), (230, -300), (300, -440), (330, -420), (290, -270), (220, -130)])
        shape(wing, None, M_RIM, 26, self.head)
        shape(wing, M_GREEN, INK, 9, self.head)
        shape(ellipse(215, -190, 30, 48, 30), M_GREEN_D, None, 0, self.head)
        # antennules
        self.ant = group(self.head, 300, -450)
        stroke(smooth([(0, 0), (-80, -30), (-170, -20)], closed=False), INK, 20, self.ant)
        stroke(smooth([(0, 0), (-80, -30), (-170, -20)], closed=False), M_RIM, 8, self.ant)
        for dy in (-12, 10):
            stroke(line((-165, -20), (-215, -20 + dy)), INK, 16, self.ant)
            stroke(line((-165, -20), (-215, -20 + dy)), M_RIM, 6, self.ant)
        # eyes on stalk
        self.eyes = group(self.head, 315, -470)
        shape(smooth([(-30, 30), (30, 30), (14, -20), (-14, -20)]), M_BLUE, INK, 8, self.eyes)
        self.eye = []
        for dx in (-34, 34):
            e = group(self.eyes, dx, -40)
            shape(circle(0, 0, 34), M_BLUE, INK, 8, e)
            shape(circle(3, -2, 25), M_EYE, None, 0, e)
            for k in (-8, 8):
                stroke(line((k - 10, -16), (k + 8, 16)), M_EYE_S, 5, e)
            self.eye.append(e)
        # clubs
        self.clubs = group(r, 360, -230)
        if clubs:
            ClubFolded(self.clubs)


class ClubFolded:
    """the folded red 'boxing glove' raptorial appendage (side)"""

    def __init__(self, parent, x=0, y=0, s=1.0):
        self.root = g = group(parent, x, y, s=s)
        shape(smooth([(-90, -110), (10, -130), (70, -60), (40, 40), (-40, 60), (-90, 10)]), M_RED, INK, 9, g)
        for k in range(3):
            stroke(smooth([(-80 + k * 10, -80 + k * 40), (-20, -100 + k * 45), (50, -70 + k * 42)], closed=False),
                   M_RED_L, 16, g)
        shape(smooth([(-90, -110), (10, -130), (70, -60), (40, 40), (-40, 60), (-90, 10)]), None, INK, 9, g)
        shape(circle(-30, 70, 52), M_RED, INK, 9, g)
        shape(circle(50, 60, 48), M_RED, INK, 9, g)
        shape(circle(30, 40, 18), M_RED_L, None, 0, g, alpha=0.6)


class ClubArm:
    """Extended striking arm: striped tube from (0,0) to the left ending in a club.
    length in px; the club end is at (-length, 0).  Animate .root rotation/scale-x for strikes."""

    def __init__(self, parent=None, x=0, y=0, length=600, s=1.0, rot=0, thick=60, club_r=70, glow=False):
        self.root = group(parent, x, y, rot=rot, s=s)
        g = self.root
        L = length
        if glow:
            shape(rrect(-L - club_r - 30, -thick / 2 - 40, L + club_r + 30, thick + 80, 60),
                  Grad([(0, "#f6ff9a", 0.0), (0.4, "#f6ff9a", 0.55), (1, "#f6ff9a", 0.0)], (0, -thick / 2 - 40), (0, thick / 2 + 40)), None, 0, g)
        tube = smooth([(0, -thick / 2), (-L * 0.5, -thick / 2 - 6), (-L, -thick / 2 + 4), (-L, thick / 2 - 4),
                       (-L * 0.5, thick / 2 + 4), (0, thick / 2)])
        shape(tube, M_RED, None, 0, g)
        n = max(3, int(L / 90))
        for i in range(n):
            xx = -40 - i * (L - 60) / n
            shape(rect(xx - 16, -thick / 2 - 4, 26, thick + 8), M_RED_L, None, 0, g)
        shape(tube, None, INK, 9, g)
        shape(ellipse(-L - club_r * 0.55, 0, club_r, club_r * 0.85), "#ff6f86" if glow else M_RED, INK, 10, g)
        shape(ellipse(-L - club_r * 0.7, -club_r * 0.25, club_r * 0.35, club_r * 0.25), M_RED_L, None, 0, g, alpha=0.7)


class MantisTop:
    """Top-down view, head pointing LEFT.  ~620 long. origin: body centre."""

    def __init__(self, parent=None, x=960, y=540, s=1.0, rot=0):
        self.root = group(parent, x, y, s=s, rot=rot, name="mantis_top")
        r = self.root
        for i, yy in enumerate((-115, -60, 0, 60, 115)):
            pass
        # legs (pink lines both sides)
        legs = group(r)
        for i in range(7):
            xx = -120 + i * 45
            for sg in (-1, 1):
                stroke(line((xx, sg * 60), (xx + 10, sg * 150)), INK, 14, legs)
                stroke(line((xx, sg * 60), (xx + 10, sg * 150)), M_RIM, 6, legs)
        # tail fan
        tail = group(r)
        for k, yy in enumerate((-80, -40, 0, 40, 80)):
            shape(circle(300, yy * 1.1, 42), None, M_RIM, 24, tail)
        for k, yy in enumerate((-80, -40, 0, 40, 80)):
            shape(circle(300, yy * 1.1, 42), M_BLUE, INK, 8, tail)
            shape(circle(310, yy * 1.1, 18), M_SPOT, None, 0, tail)
        # body segments
        body = smooth([(-190, -90), (0, -105), (180, -95), (270, -70), (280, 0), (270, 70), (180, 95), (0, 105), (-190, 90), (-220, 0)])
        shape(body, M_GREEN_D, INK, 10, r)
        for k in range(6):
            xx = -70 + k * 55
            shape(rrect(xx + 6, -88, 38, 176, 18), M_GREEN, None, 0, r)
            stroke(line((xx, -96), (xx, 96)), INK, 8, r)
        shape(body, None, INK, 10, r)
        shape(ellipse(-150, 0, 70, 80), M_GREEN, None, 0, r)
        # raptorial wings
        for sg in (-1, 1):
            wg = smooth([(-230, sg * 40), (-180, sg * 150), (-110, sg * 175), (-90, sg * 120), (-160, sg * 50)])
            shape(wg, None, M_RIM, 24, r)
            shape(wg, M_GREEN, INK, 9, r)
            shape(ellipse(-135, sg * 135, 22, 26), M_GREEN_D, None, 0, r)
        # clubs in front
        for sg in (-1, 1):
            shape(circle(-250, sg * 38, 36), M_RED, INK, 9, r)
            stroke(line((-262, sg * 20), (-238, sg * 56)), M_RED_L, 10, r)
        # head/eyes
        shape(smooth([(-260, -30), (-220, 0), (-260, 30), (-300, 0)]), M_BLUE, INK, 8, r)
        for sg in (-1, 1):
            shape(circle(-300, sg * 34, 26), M_EYE, INK, 8, r)
            stroke(line((-310, sg * 30 - 12), (-292, sg * 30 + 12)), M_EYE_S, 5, r)
            stroke(smooth([(-290, sg * 30), (-350, sg * 70), (-380, sg * 120)], closed=False), INK, 12, r)
            stroke(smooth([(-290, sg * 30), (-350, sg * 70), (-380, sg * 120)], closed=False), M_RIM, 5, r)


class MantisEyesBig:
    """Huge close-up of the eye stalks (fills frame).  origin: base of the stalks (bottom centre).
    .eyeL / .eyeR are pivots (rotate for independent eye movement)."""

    def __init__(self, parent=None, x=960, y=1080, s=1.0):
        self.root = group(parent, x, y, s=s, name="mantis_eyes")
        r = self.root
        # body hint (green/navy/pink bands at bottom)
        for sg in (-1, 1):
            stroke(smooth([(sg * 120, -40), (sg * 500, -110), (sg * 980, -40)], closed=False), INK, 30, r)
            stroke(smooth([(sg * 120, -40), (sg * 500, -110), (sg * 980, -40)], closed=False), M_RIM, 14, r)
        shape(poly([(-500, 0), (-300, -60), (-140, -80), (140, -80), (300, -60), (500, 0)]), M_GREEN, INK, 10, r)
        shape(poly([(-140, 0), (-130, -90), (130, -90), (140, 0)]), M_NAVY, INK, 10, r)
        for sg in (-1, 1):
            stroke(line((sg * 220, -70), (sg * 330, 0)), M_RIM, 26, r)
            stroke(line((sg * 220, -70), (sg * 330, 0)), INK, 6, r)
        # Y-shaped stalk (blue heart)
        shape(smooth([(-330, -560), (-190, -440), (0, -430), (190, -440), (330, -560), (330, -400), (190, -240),
                      (100, -120), (0, -100), (-100, -120), (-190, -240), (-330, -400)]), M_BLUE, INK, 12, r)
        self.eyeL = group(r, -330, -520)
        self.eyeR = group(r, 330, -520)
        for sg, e in ((-1, self.eyeL), (1, self.eyeR)):
            shape(smooth([(-60, 60), (60, 60), (70, -60), (-70, -60)]), M_BLUE, INK, 12, e)
            shape(circle(0, -150, 160), M_BLUE, INK, 12, e)
            shape(circle(sg * 10, -165, 140), M_EYE, INK, 10, e)
            for k in (-70, -10, 50):
                stroke(line((k - 40, -250), (k + 40, -70)), M_EYE_S, 14, e)
            shape(circle(sg * 10, -165, 140), None, INK, 10, e)


class MantisFaceClose:
    """Front close-up (head + folded clubs + wings) used for the 'devastating weapons' shot.
    origin: centre of frame region; designed for a 1920x1080 fill at s=1."""

    def __init__(self, parent=None, x=960, y=540, s=1.0):
        self.root = group(parent, x, y, s=s, name="mantis_face")
        r = self.root
        # abdomen at right
        shape(smooth([(300, 120), (560, 150), (860, 330), (900, 600), (300, 600)]), M_GREEN_D, INK, 14, r)
        for k in range(4):
            xx = 380 + k * 140
            shape(smooth([(xx, 200 + k * 30), (xx + 90, 220 + k * 40), (xx + 60, 600), (xx - 20, 600)]), M_GREEN, None, 0, r)
            stroke(smooth([(xx - 10, 190 + k * 35), (xx + 60, 380), (xx + 20, 600)], closed=False), INK, 14, r)
        # torso
        shape(smooth([(-200, -280), (0, -330), (200, -280), (200, 600), (-200, 600)]), M_NAVY, INK, 14, r)
        # antennules
        for sg in (-1, 1):
            pts = [(sg * 20, -300), (sg * 200, -250), (sg * 310, -170)]
            stroke(smooth(pts, closed=False), INK, 34, r)
            stroke(smooth(pts, closed=False), M_RIM, 16, r)
            for dy in (-18, 18):
                stroke(line((sg * 300, -170), (sg * 360, -170 + dy)), INK, 28, r)
                stroke(line((sg * 300, -170), (sg * 360, -170 + dy)), M_RIM, 12, r)
        # wings
        for sg in (-1, 1):
            wg = smooth([(sg * 40, -300), (sg * 200, -150), (sg * 300, 100), (sg * 290, 260), (sg * 200, 300),
                         (sg * 120, 150), (sg * 60, -100)])
            shape(wg, None, M_RIM, 46, r)
            shape(wg, M_GREEN, INK, 14, r)
            shape(ellipse(sg * 220, 200, 55, 75, sg * 20), M_GREEN_D, None, 0, r)
        # clubs
        for sg in (-1, 1):
            cx = sg * 75
            cg = smooth([(cx - 70, -150), (cx + 60, -160), (cx + 80, 0), (cx + 60, 120), (cx - 20, 150), (cx - 80, 60)])
            shape(cg, M_RED, INK, 13, r)
            for k in range(3):
                stroke(smooth([(cx - 65, -120 + k * 70), (cx, -140 + k * 70), (cx + 70, -110 + k * 70)], closed=False),
                       M_RED_L, 24, r)
            shape(cg, None, INK, 13, r)
            shape(circle(cx - 5, 170, 70), M_RED, INK, 13, r)
        # head / eyes
        shape(smooth([(-70, -420), (70, -420), (40, -330), (0, -290, "k"), (-40, -330)]), M_BLUE, INK, 12, r)
        self.eyes = []
        for sg in (-1, 1):
            e = group(r, sg * 95, -460)
            shape(circle(0, 0, 80), M_BLUE, INK, 12, e)
            shape(circle(sg * 4, -4, 62), M_EYE, None, 0, e)
            for k in (-24, 6, 36):
                stroke(line((k - 28, -44), (k + 20, 40)), M_EYE_S, 11, e)
            stroke(line((-60, -40 - sg * 14), (60, -40 + sg * 14)), INK, 14, e)
            self.eyes.append(e)
