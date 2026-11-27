"""Other crustaceans & sea life in the channel style."""
from .core import *
from .creatures import INK
import random


def cute_eye(parent, x, y, r=14):
    shape(circle(x, y, r), INK, None, 0, parent)
    shape(circle(x - r * 0.3, y - r * 0.35, r * 0.32), "#ffffff", None, 0, parent)


def stalk_eye(parent, x, y, h=50, r=20, lash=False, col="#ffb02e"):
    stroke(line((x, y), (x, y - h)), INK, 22, parent)
    stroke(line((x, y), (x, y - h)), col, 10, parent)
    shape(circle(x, y - h - r * 0.5, r), "#ffffff", INK, 7, parent)
    shape(circle(x + 2, y - h - r * 0.5, r * 0.45), INK, None, 0, parent)
    if lash:
        for k in (-1, 0, 1):
            stroke(line((x + k * 8, y - h - r * 1.4), (x + k * 12, y - h - r * 1.9)), INK, 4, parent)


def limb(parent, pts, col, w=11):
    stroke(smooth(pts, closed=False), INK, w * 2, parent)
    stroke(smooth(pts, closed=False), col, w, parent)


class CrabSide:
    """chunky orange cartoon crab (3/4 view, like the lineup).  ~420 wide. origin: ground centre."""

    def __init__(self, parent=None, x=960, y=900, s=1.0, flip=False, col="#ff9a1a", dark="#d9700a", face=True):
        self.root = r = group(parent, x, y, s=(-s if flip else s, s), name="crab")
        for i in range(4):
            for sg in (-1, 1):
                bx = sg * (80 + i * 22)
                limb(r, [(bx, -90), (bx + sg * 70, -110), (bx + sg * 110, -40), (bx + sg * 120, 0)], col)
        body = smooth([(-200, -120), (-120, -190), (0, -205), (130, -190), (205, -120), (180, -70), (0, -55), (-180, -70)])
        shape(body, col, INK, 9, r)
        shape(smooth([(-175, -85), (0, -70), (175, -85), (150, -60), (0, -48), (-150, -60)]), dark, None, 0, r)
        for sg in (-1, 1):
            cl = group(r, sg * 200, -120)
            shape(smooth([(0, 0), (sg * 60, -20), (sg * 150, 10), (sg * 170, 80), (sg * 120, 110), (sg * 60, 70)]), col, INK, 9, cl)
            shape(smooth([(sg * 110, 40), (sg * 200, 60), (sg * 210, 110), (sg * 140, 100)]), col, INK, 9, cl)
        if face:
            cute_eye(r, -40, -160, 13)
            cute_eye(r, 40, -160, 13)
            stroke(smooth([(-12, -132), (0, -124), (12, -132)], closed=False), INK, 6, r)


class CrabFront:
    """front-view crab with eye stalks; eggs=True shows the yellow egg mass under the body.
    ~520 wide. origin ground centre."""

    def __init__(self, parent=None, x=960, y=900, s=1.0, col="#ff9a1a", dark="#ff7a00", eggs=False, claws_up=False,
                 mouth="o", lash=True, belly=None):
        self.root = r = group(parent, x, y, s=s, name="crabf")
        for i in range(3):
            for sg in (-1, 1):
                bx = sg * (60 + i * 30)
                limb(r, [(bx, -120), (bx + sg * 50, -60), (bx + sg * 60, 0)], col)
        self.claws = []
        for sg in (-1, 1):
            cg = group(r, sg * 150, -200)
            if claws_up:
                limb(cg, [(0, 0), (sg * 60, -40), (sg * 70, -150)], col, 16)
                shape(smooth([(sg * 40, -150), (sg * 20, -250), (sg * 60, -290), (sg * 100, -230), (sg * 100, -160)]), col, INK, 9, cg)
                shape(smooth([(sg * 70, -230), (sg * 120, -310), (sg * 140, -250), (sg * 110, -200)]), col, INK, 9, cg)
            else:
                shape(smooth([(0, 0), (sg * 80, -30), (sg * 150, 20), (sg * 150, 90), (sg * 90, 110), (sg * 40, 60)]), col, INK, 9, cg)
                shape(smooth([(sg * 120, 60), (sg * 200, 90), (sg * 180, 140), (sg * 120, 120)]), col, INK, 9, cg)
            self.claws.append(cg)
        body = smooth([(-190, -150), (-120, -250), (0, -270), (120, -250), (190, -150), (150, -60), (0, -40), (-150, -60)])
        shape(body, col, INK, 9, r)
        shape(smooth([(-170, -150), (0, -170), (170, -150), (140, -80), (0, -60), (-140, -80)]), belly or dark, None, 0, r)
        shape(body, None, INK, 9, r)
        self.eggs = group(r)
        if eggs:
            shape(smooth([(-120, -150), (0, -165), (120, -150), (130, -60), (60, -10), (-60, -10), (-130, -60)]),
                  "#ffd21a", "#ffb000", 6, self.eggs)
            rnd = random.Random(3)
            for i in range(40):
                shape(circle(rnd.uniform(-100, 100), rnd.uniform(-140, -30), 6), "#fff07a", None, 0, self.eggs, alpha=0.8)
        stalk_eye(r, -40, -255, 35, 18, lash, col)
        stalk_eye(r, 40, -255, 35, 18, lash, col)
        if mouth == "o":
            shape(ellipse(0, -210, 10, 16), "#ffffff", INK, 5, r)
        elif mouth == "smile":
            stroke(smooth([(-16, -215), (0, -205), (16, -215)], closed=False), INK, 6, r)
        elif mouth == "uh":
            shape(ellipse(0, -205, 26, 12), "#f4a0b0", INK, 5, r)


class Lobster:
    """blue (or any colour) lobster, upright pose for the lineup. ~450 wide, ~560 tall. origin ground centre."""

    def __init__(self, parent=None, x=960, y=900, s=1.0, col="#1e5ff0", dark="#1440b8"):
        self.root = r = group(parent, x, y, s=s, name="lobster")
        for a in (-40, -15, 15, 40):
            sa = math.sin(math.radians(a))
            shape(smooth([(0, -40), (sa * 80, -5), (sa * 100 + 15, 20), (sa * 100 - 15, 20)]), col, INK, 7, r)
        for k in range(5):
            shape(ellipse(0, -60 - k * 42, 58 - k * 2, 26), col, INK, 7, r)
        for k in range(4):
            for sg in (-1, 1):
                limb(r, [(sg * 40, -270 - k * 30), (sg * (120 + k * 10), -300 - k * 30), (sg * (170 + k * 12), -230 - k * 20)], col, 8)
        shape(smooth([(0, -470), (60, -420), (70, -320), (50, -260), (0, -250), (-50, -260), (-70, -320), (-60, -420)]),
              col, INK, 8, r)
        stroke(line((0, -450), (0, -270)), dark, 6, r)
        cute_eye(r, -30, -440, 9)
        cute_eye(r, 30, -440, 9)
        for sg in (-1, 1):
            stroke(smooth([(sg * 10, -470), (sg * 120, -560), (sg * 240, -420)], closed=False), INK, 6, r)
        for sg in (-1, 1):
            limb(r, [(sg * 50, -400), (sg * 130, -440), (sg * 170, -530)], col, 16)
            cg = group(r, sg * 175, -560)
            shape(smooth([(0, 40), (sg * -40, 0), (sg * -30, -80), (0, -120), (sg * 20, -60), (sg * 30, 20)]), col, INK, 8, cg)
            shape(smooth([(sg * 20, -40), (sg * 50, -100), (sg * 70, -60), (sg * 40, 10)]), col, INK, 8, cg)
            for k in range(4):
                shape(poly([(sg * 22, -60 + k * 15), (sg * 32, -55 + k * 15), (sg * 22, -50 + k * 15)]), "#ffffff", None, 0, cg)


class Shrimp:
    """red/orange cartoon shrimp, side view facing LEFT. ~520 long. origin ground centre."""

    def __init__(self, parent=None, x=960, y=900, s=1.0, flip=False, col="#f2421b", dark="#c22a0c"):
        self.root = r = group(parent, x, y, s=(-s if flip else s, s), name="shrimp")
        segs = [(-120, -220, 70), (-40, -230, 62), (30, -215, 55), (90, -185, 48), (140, -145, 40), (170, -100, 34)]
        for k in range(6):
            limb(r, [(-170 + k * 45, -150), (-185 + k * 48, -40)], col, 5)
        shape(smooth([(170, -80), (230, -40), (250, 30), (200, 10), (170, 40), (150, -20)]), col, INK, 7, r)
        for (cx, cy, rr) in reversed(segs):
            shape(circle(cx, cy, rr), col, INK, 8, r)
        shape(smooth([(-260, -210), (-160, -280), (-80, -270), (-60, -170), (-140, -150), (-250, -170)]), col, INK, 8, r)
        stroke(smooth([(-250, -200), (-330, -260), (-400, -150), (-380, -40)], closed=False), INK, 5, r)
        stroke(smooth([(-240, -190), (-310, -170), (-360, -60)], closed=False), INK, 5, r)
        stroke(line((-260, -215), (-320, -230)), INK, 6, r)
        cute_eye(r, -190, -235, 13)


class Isopod:
    """giant isopod - cream segmented armour, dark eyes.  ~420 long, facing LEFT. origin ground centre."""

    def __init__(self, parent=None, x=960, y=900, s=1.0, col="#f2efe6"):
        self.root = r = group(parent, x, y, s=s, name="isopod")
        shape(smooth([(-210, -40), (-180, -220), (0, -280), (180, -230), (220, -60), (0, -20)]), col, INK, 8, r)
        for k in range(6):
            xx = -120 + k * 55
            stroke(smooth([(xx, -255 + abs(k - 2.5) * 6), (xx + 20, -150), (xx + 10, -35)], closed=False), INK, 6, r)
        shape(smooth([(-215, -60), (-200, -150), (-150, -130), (-140, -60)]), "#e3ded0", INK, 7, r)
        shape(poly([(-200, -125), (-160, -115), (-170, -80), (-205, -90)]), "#2a2a2a", None, 0, r)
        for k in range(7):
            stroke(line((-150 + k * 50, -25), (-160 + k * 50, 5)), INK, 8, r)
        stroke(smooth([(-215, -70), (-280, -40), (-300, 0)], closed=False), INK, 5, r)


class LobsterDiagram:
    """top-down lobster for the anatomy diagram.  Parts are separate groups so they can be revealed:
    .head (cephalothorax), .abdomen, .legs, .antennae, .claws.  red=False draws the pale generic version.
    origin = centre of the carapace."""

    def __init__(self, parent=None, x=960, y=420, s=1.0, red=True):
        col = "#ee1c25" if red else "#fde2c8"
        self.root = r = group(parent, x, y, s=s, name="lobdiag")
        self.antennae = group(r)
        for sg in (-1, 1):
            stroke(smooth([(sg * 15, -150), (sg * 120, -260), (sg * 240, -150), (sg * 280, -100)], closed=False),
                   "#6b2a2a" if red else "#555555", 4, self.antennae)
        self.legs = group(r)
        for k in range(4):
            for sg in (-1, 1):
                pts = [(sg * 60, -60 + k * 40), (sg * 150, -100 + k * 45), (sg * 190, -10 + k * 50)]
                stroke(poly(pts, closed=False), INK, 20, self.legs)
                stroke(poly(pts, closed=False), col, 10, self.legs)
        self.claws = group(r)
        for sg in (-1, 1):
            arm = [(sg * 60, -110), (sg * 160, -150), (sg * 190, -250)]
            stroke(poly(arm, closed=False), INK, 30, self.claws)
            stroke(poly(arm, closed=False), col, 18, self.claws)
            cg = group(self.claws, sg * 195, -270)
            shape(smooth([(0, 30), (sg * -40, -10), (sg * -35, -90), (0, -120), (sg * 10, -60), (sg * 25, 10)]), col, INK, 8, cg)
            shape(smooth([(sg * 15, -40), (sg * 45, -105), (sg * 65, -65), (sg * 35, 10)]), col, INK, 8, cg)
        self.abdomen = group(r)
        for k in range(6):
            shape(rrect(-60 + k * 2, 110 + k * 40, 120 - k * 4, 46, 18), col, INK, 7, self.abdomen)
        for a in (-50, -20, 20, 50):
            sa = math.sin(math.radians(a))
            shape(smooth([(0, 345), (sa * 70, 390), (sa * 85 + 18, 420), (sa * 85 - 18, 420)]), col, INK, 7, self.abdomen)
        self.head = group(r)
        shape(smooth([(0, -170, "k"), (55, -120), (75, 0), (60, 110), (0, 125), (-60, 110), (-75, 0), (-55, -120)]),
              col, INK, 8, self.head)
        cute_eye(self.head, -35, -120, 9)
        cute_eye(self.head, 35, -120, 9)


class Zoea:
    """crab larva (zoea): pale body, huge black eye, dorsal spike, curled tail.  ~330 tall. origin centre."""

    def __init__(self, parent=None, x=960, y=540, s=1.0, rot=0, flip=False):
        self.root = r = group(parent, x, y, s=(-s if flip else s, s), rot=rot, name="zoea")
        col, ln = "#f4f0c0", "#b5ad6e"
        shape(smooth([(-10, -170, "k"), (25, -60), (10, -40), (-25, -60)]), col, ln, 4, r)
        for k in range(4):
            shape(ellipse(-45 + k * 10, 60 + k * 30, 22, 16), col, ln, 4, r)
        shape(smooth([(-20, 160), (30, 185), (70, 150), (40, 170)]), col, ln, 4, r)
        shape(smooth([(-90, -30), (-60, -80), (20, -90), (80, -40), (70, 30), (0, 50), (-70, 30)]), col, ln, 5, r)
        for k in range(3):
            stroke(line((50, 10 + k * 15), (110, 30 + k * 20)), ln, 5, r)
        shape(circle(55, -30, 32), INK, None, 0, r)
        shape(circle(45, -42, 8), "#ffffff", None, 0, r, alpha=0.6)


class Egg:
    def __init__(self, parent=None, x=0, y=0, r=60, col="#ff9d0a"):
        self.root = g = group(parent, x, y)
        shape(circle(0, 0, r), Grad([(0, "#ffd24a"), (1, col)], (-r * 0.3, -r * 0.3), radial=True, r=r * 1.2), "#e07a00", 5, g)
        shape(ellipse(-r * 0.35, -r * 0.35, r * 0.25, r * 0.18, -30), "#fff4c0", None, 0, g, alpha=0.8)


class Fish:
    """tuna-ish fish facing LEFT. ~560 long"""

    def __init__(self, parent=None, x=0, y=0, s=1.0, col="#7fa3cf", belly="#d9e3ef"):
        self.root = r = group(parent, x, y, s=s, name="fish")
        shape(poly([(200, 0), (300, -90), (280, 0), (300, 90)]), "#9fb8d6", INK, 6, r)
        shape(smooth([(-260, 10), (-150, -70), (50, -80), (210, -10), (50, 60), (-150, 60)]), col, INK, 7, r)
        shape(smooth([(-240, 20), (-100, 50), (100, 30), (200, 0), (50, 60), (-150, 60)]), belly, None, 0, r)
        shape(poly([(-20, -75), (40, -140), (60, -78)]), col, INK, 6, r)
        stroke(smooth([(-170, -40), (-150, 0), (-170, 40)], closed=False), INK, 5, r)
        shape(circle(-210, -10, 12), "#ffffff", INK, 4, r)
        shape(circle(-212, -10, 5), INK, None, 0, r)


class Manta:
    """manta ray, dark blue.  ~720 wide"""

    def __init__(self, parent=None, x=0, y=0, s=1.0, col="#33507a"):
        self.root = r = group(parent, x, y, s=s, name="manta")
        shape(smooth([(0, -120), (180, -60), (360, 60, "k"), (150, 60), (40, 140), (-40, 140), (-150, 60), (-360, 60, "k"),
                      (-180, -60)]), col, INK, 7, r)
        stroke(smooth([(0, 140), (20, 260), (-10, 380)], closed=False), INK, 6, r)


class SpiderCrabSilhouette:
    """giant spider crab silhouette with huge spindly legs.  ~2000 wide. origin body centre"""

    def __init__(self, parent=None, x=960, y=540, s=1.0, col="#000000"):
        self.root = r = group(parent, x, y, s=s)
        for sg in (-1, 1):
            for k in range(4):
                p0 = (sg * 90, -30 + k * 30)
                p1 = (sg * (300 + k * 40), -120 + k * 90)
                p2 = (sg * (620 + k * 60), 80 + k * 110)
                p3 = (sg * (820 + k * 30), 30 + k * 150)
                stroke(poly([p0, p1, p2, p3], closed=False), col, 34, r, taper=(1.3, 0.5))
        shape(smooth([(-150, -60), (-80, -160), (80, -160), (150, -60), (140, 80), (0, 140), (-140, 80)]), col, None, 0, r)
        for sg in (-1, 1):
            arm = [(sg * 70, -140), (sg * 300, -420), (sg * 800, -520), (sg * 980, -470)]
            stroke(poly(arm, closed=False), col, 44, r, taper=(1.2, 0.7))
