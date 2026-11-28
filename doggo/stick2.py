"""Stick2: the "you" stickman with costumes (drawn between body and arms, hats on the head) and extra acting poses.

costume: None | caveman | egypt | roman | knight | pirate | victorian | cowboy | modern | explorer
extra legs:  cross | cross2 | squat | tiptoe | kneel2 | sprawl
extra arms:  telescope | pat | knock | pull | scratch | offer | thumbs | brush | lift | rub | grab | cling | wave2 | hug2
extra eyes:  pin | blue (pin, used when frozen)
Anchor points (actor-local px at s=1, origin at the feet): shoulders (+-48,-225), head centre (0,-308), eyes y=-316.
"""
import math
from .core import *
from .chars import Stickman, INK, WHITE

SKIN_CAVE = "#f2a33a"


def hand(name):
    """actor-local (x, y) at s=1 of the right hand (screen right) for arm poses that hold things"""
    return {"telescope": (64, -315), "pat": (215, -245), "knock": (132, -297), "pull": (8, -387), "offer": (150, -210),
            "thumbs": (150, -215), "brush": (150, -125), "lift": (80, -387), "grab": (250, -155), "reach": (200, -273),
            "hold": (40, -171), "cling": (14, -400), "rub": (0, -190)}[name]


class Stick2(Stickman):
    def __init__(self, parent=None, x=960, y=900, s=1.0, flip=False, eyes="dot", mouth="flat", arms="down",
                 legs="stand", brows="none", ink=INK, costume=None, body=WHITE):
        self.ink = ink
        self.costume = costume
        self.slot_parent = {}
        self.root = group(parent, x, y, s=(-s if flip else s, s), name="stick")
        o = group(self.root, 0, 0)
        self.o = o
        self.LW = 10
        self.legs = group(o)
        self._init_slots({"legs": (self.legs, legs)})
        self.body = group(o, 0, -95)
        shape(smooth([(-50, -150), (50, -150), (48, -20, "k"), (40, 0, "k"), (-40, 0, "k"), (-48, -20, "k")]),
              body, ink, self.LW, self.body)
        stroke(smooth([(2, -120), (-5, -100), (4, -80), (-4, -60), (3, -40)], closed=False), ink, 5, self.body)
        self._wear_body(costume)
        self._init_slots({"btint": (self.body, "none")})
        self.arms = group(o, 0, -95)
        self._init_slots({"arms": (self.arms, arms)})
        self.head = group(o, 0, -230)
        shape(circle(0, -78, 82), WHITE, ink, self.LW + 1, self.head)
        self._init_slots({"tint": (self.head, "none")})
        self._wear_under_face(costume)
        self.face = group(self.head, 0, -78)
        self._init_slots({"eyes": (self.face, eyes), "mouth": (self.face, mouth), "brows": (self.face, brows)})
        self._wear_head(costume)

    # ------------------------------------------------------------ costumes
    def _wear_body(self, c):
        b, ink = self.body, self.ink
        if c == "caveman":
            shape(smooth([(-52, -150, "k"), (30, -150, "k"), (52, -110), (50, -20, "k"), (40, 10, "k"), (20, -6, "k"),
                          (0, 14, "k"), (-20, -4, "k"), (-42, 12, "k"), (-50, -30)]), SKIN_CAVE, ink, 7, b)
            for (sx, sy, r) in ((-20, -110, 9), (18, -70, 11), (-28, -40, 7), (30, -120, 6), (0, -20, 6)):
                shape(circle(sx, sy, r), "#71401e", None, 0, b)
        elif c == "roman":
            shape(smooth([(-50, -150, "k"), (-10, -150, "k"), (50, -60), (48, 0, "k"), (-40, 0, "k"), (-48, -20)]),
                  "#fbf6ea", ink, 7, b)
            stroke(smooth([(-10, -150), (24, -100), (50, -60)], closed=False), "#c0392b", 9, b)
        elif c == "egypt":
            shape(smooth([(-48, -60, "k"), (48, -60, "k"), (46, 0, "k"), (-46, 0, "k")]), "#fbf6ea", ink, 6, b)
            stroke(line((-48, -60), (48, -60)), "#e0a526", 10, b)
            shape(smooth([(-46, -150, "k"), (46, -150, "k"), (40, -118), (0, -104), (-40, -118)]), "#2b7bd3", ink, 6, b)
            for k in range(-36, 40, 14):
                stroke(line((k, -146), (k * 0.8, -112)), "#e0a526", 5, b)
        elif c == "knight":
            shape(smooth([(-50, -150, "k"), (50, -150, "k"), (48, -20, "k"), (40, 0, "k"), (-40, 0, "k"), (-48, -20, "k")]),
                  "#c9ced6", ink, 7, b)
            shape(smooth([(-30, -130, "k"), (30, -130, "k"), (28, -50), (0, -20, "k"), (-28, -50)]), "#c0392b", ink, 6, b)
            stroke(line((0, -122), (0, -40)), "#ffd23a", 7, b)
            stroke(line((-22, -95), (22, -95)), "#ffd23a", 7, b)
        elif c == "pirate":
            for k in range(-140, 0, 28):
                stroke(line((-48, k + 8), (48, k + 8)), "#e8302a", 9, b)
            stroke(line((-49, -40), (49, -40)), "#3b2416", 12, b)
            shape(rrect(-10, -50, 20, 20, 3), "#ffd23a", ink, 4, b)
        elif c == "victorian":
            shape(smooth([(-50, -150, "k"), (50, -150, "k"), (48, -20, "k"), (40, 0, "k"), (-40, 0, "k"), (-48, -20, "k")]),
                  "#3a3f5c", ink, 7, b)
            shape(poly([(-16, -150), (16, -150), (0, -96)]), WHITE, ink, 5, b)
            shape(poly([(-14, -146), (0, -136), (14, -146), (14, -132), (0, -138), (-14, -132)]), "#c0392b", ink, 3, b)
            stroke(smooth([(10, -70), (30, -64), (40, -76)], closed=False), "#ffd23a", 4, b)
        elif c == "cowboy":
            shape(smooth([(-50, -150, "k"), (-22, -150, "k"), (-16, 0, "k"), (-40, 0, "k"), (-48, -20)]), "#a86a35", ink, 6, b)
            shape(smooth([(50, -150, "k"), (22, -150, "k"), (16, 0, "k"), (40, 0, "k"), (48, -20)]), "#a86a35", ink, 6, b)
            stroke(line((-48, -26), (48, -26)), "#5a3418", 11, b)
            shape(rrect(-14, -36, 28, 20, 4), "#ffd23a", ink, 4, b)
        elif c == "modern":
            shape(smooth([(-50, -150, "k"), (50, -150, "k"), (48, -20, "k"), (40, 0, "k"), (-40, 0, "k"), (-48, -20, "k")]),
                  "#3d8bfd", ink, 7, b)
            text("TP", 0, -84, 46, FONT_TITLE, WHITE, parent=b)
        elif c == "explorer":
            shape(smooth([(-50, -150, "k"), (50, -150, "k"), (48, -20, "k"), (40, 0, "k"), (-40, 0, "k"), (-48, -20, "k")]),
                  "#d9b77a", ink, 7, b)
            for sx in (-26, 26):
                shape(rrect(sx - 14, -120, 28, 26, 4), "#c49a5c", ink, 4, b)
            stroke(line((-49, -36), (49, -36)), "#6b4a2a", 9, b)

    def _wear_under_face(self, c):
        h, ink = self.head, self.ink
        if c == "caveman":                       # wild hair behind/around the top of the head
            pts = []
            for k in range(13):
                a = math.radians(200 + k * 140 / 12)
                r = 92 if k % 2 == 0 else 74
                pts.append((math.cos(a) * r, -78 + math.sin(a) * r, "k"))
            pts += [(74, -98), (40, -128), (0, -136), (-40, -128), (-74, -98)]
            shape(smooth(pts), "#3b2416", ink, 6, h)
        if c == "victorian":
            stroke(smooth([(-34, -44), (-14, -52), (0, -46), (14, -52), (34, -44)], closed=False), "#3b2416", 9, h)

    def _wear_head(self, c):
        h, ink = self.head, self.ink
        if c == "caveman":
            from .hosts import bone
            bone(h, (20, -168), (78, -150), r=10, w=12, lw=5)
        elif c == "roman":
            for sd in (-1, 1):
                for k in range(6):
                    a = math.radians(200 + k * 14) if sd < 0 else math.radians(340 - k * 14)
                    cx, cy = math.cos(a) * 84, -78 + math.sin(a) * 84
                    shape(ellipse(cx, cy, 14, 7, rot=math.degrees(a) + 90), "#4f9a2f", ink, 3, h)
        elif c == "egypt":
            shape(smooth([(-86, -110), (-60, -168), (0, -182), (60, -168), (86, -110), (100, -10, "k"), (70, -10, "k"),
                          (62, -80), (0, -96), (-62, -80), (-70, -10, "k"), (-100, -10, "k")]), "#2b7bd3", ink, 7, h)
            for sd in (-1, 1):
                for k in range(4):
                    stroke(line((sd * (64 + k * 2), -90 + k * 22), (sd * (96 - k * 2), -84 + k * 22)), "#e0a526", 7, h)
            shape(smooth([(-62, -160), (62, -160), (56, -142), (-56, -142)]), "#e0a526", ink, 4, h)
        elif c == "knight":
            shape(smooth([(-90, -70, "k"), (-84, -130), (-40, -170), (0, -176), (40, -170), (84, -130), (90, -70, "k"),
                          (88, 10, "k"), (-88, 10, "k")]), "#c9ced6", ink, 7, h)
            shape(rrect(-60, -98, 120, 26, 8), "#2f3340", ink, 5, h)
            for k in (-30, 0, 30):
                shape(circle(k, -40, 5), "#2f3340", None, 0, h)
            shape(smooth([(-10, -176), (20, -230), (60, -250), (40, -200), (14, -174)]), "#e8302a", ink, 5, h)
        elif c == "pirate":
            shape(smooth([(-120, -136, "k"), (-60, -196), (0, -170), (60, -196), (120, -136, "k"), (60, -146), (0, -138),
                          (-60, -146)]), "#222222", ink, 6, h)
            from .ancient import sparkle4
            shape(circle(0, -168, 12), WHITE, ink, 3, h)
            shape(circle(34, -86, 22), "#222222", None, 0, h)
            stroke(line((-70, -120), (80, -60)), "#222222", 5, h)
        elif c == "victorian":
            shape(rrect(-58, -250, 116, 110, 8), "#1f1f26", ink, 6, h)
            stroke(line((-58, -162), (58, -162)), "#c0392b", 12, h)
            shape(rrect(-100, -150, 200, 22, 10), "#1f1f26", ink, 6, h)
        elif c == "cowboy":
            shape(smooth([(-140, -132, "k"), (-90, -142), (-70, -200), (-30, -226), (0, -204), (30, -226), (70, -200),
                          (90, -142), (140, -132, "k"), (120, -118), (0, -128), (-120, -118)]), "#a86a35", ink, 7, h)
            stroke(smooth([(-74, -152), (0, -160), (74, -152)], closed=False), "#5a3418", 12, h)
        elif c == "modern":
            shape(smooth([(-84, -100), (-70, -150), (0, -168), (70, -150), (84, -100, "k"), (170, -100, "k"), (160, -84),
                          (-84, -84)]), "#e8302a", ink, 6, h)
        elif c == "explorer":
            shape(smooth([(-120, -120, "k"), (-80, -136), (-70, -190), (0, -214), (70, -190), (80, -136), (120, -120, "k"),
                          (0, -112)]), "#e8d6a8", ink, 6, h)
            stroke(smooth([(-74, -146), (0, -152), (74, -146)], closed=False), "#8a6a3a", 10, h)

    # ------------------------------------------------------------ extra poses
    TINTS = {"hot": "#ff8f8f", "cold": "#8fd0ff", "sick": "#a8d86a", "red": "#ff6a5a", "pale": "#dcdce6"}

    def build_option(self, slot, val, g):
        ink, LW = self.ink, self.LW
        if slot in ("tint", "btint"):
            col = self.TINTS.get(val)
            if col is None:
                return
            if slot == "btint":
                shape(smooth([(-44, -144), (44, -144), (43, -22, "k"), (36, -6, "k"), (-36, -6, "k"), (-43, -22, "k")]), col, None, 0, g,
                      alpha=0.6)
                return
            shape(circle(0, -78, 76), col, None, 0, g, alpha=0.62)
            import random as _r
            rnd = _r.Random(7)
            if val == "hot":
                for k in range(12):
                    shape(circle(rnd.uniform(-55, 55), rnd.uniform(-40, 20) - 78, rnd.uniform(3, 5)), "#d84a4a", None, 0, g, alpha=0.7)
                for (sx, sy) in ((70, -130), (-76, -110)):
                    shape(path(f"M{sx},{sy} q-12,22 0,30 q12,-8 0,-30 Z"), "#7cc4f5", ink, 3, g)
            elif val == "cold":
                for k in range(6):
                    x0, y0 = rnd.uniform(-60, 60), rnd.uniform(-150, -120)
                    stroke(line((x0, y0), (x0 + rnd.uniform(-8, 8), y0 + 18)), WHITE, 5, g)
            elif val == "sick":
                for k in range(8):
                    shape(circle(rnd.uniform(-55, 55), rnd.uniform(-60, 20) - 78, rnd.uniform(5, 9)), "#6b9a3a", None, 0, g, alpha=0.7)
            return
        if slot == "legs":
            P = {"cross": ([(-28, -100), (12, -48), (34, 0)], [(28, -100), (-12, -48), (-34, 0)]),
                 "cross2": ([(-28, -100), (-2, -50), (-38, 0)], [(28, -100), (2, -50), (38, 0)]),
                 "squat": ([(-28, -100), (-86, -84), (-62, 0)], [(28, -100), (86, -84), (62, 0)]),
                 "tiptoe": ([(-24, -100), (-28, -40), (-20, 6)], [(24, -100), (28, -40), (20, 6)]),
                 "kneel2": ([(-28, -100), (-40, -40), (-90, -10)], [(28, -100), (60, -60), (50, 0)]),
                 "sprawl": ([(-28, -100), (-90, -80), (-150, -60)], [(28, -100), (90, -110), (150, -130)])}.get(val)
            if P:
                for pts in P:
                    stroke(smooth(pts, closed=False), ink, LW, g)
                if val == "squat":
                    stroke(line((-62, 0), (-84, 0)), ink, LW, g)
                    stroke(line((62, 0), (84, 0)), ink, LW, g)
                return
        elif slot == "arms":
            P = {"telescope": ([(-48, -130), (-30, -175), (24, -212)], [(48, -130), (84, -160), (64, -220)]),
                 "pat": ([(-46, -138), (-80, -30)], [(48, -130), (130, -140), (215, -150)]),
                 "knock": ([(-46, -138), (-80, -30)], [(48, -130), (116, -150), (132, -202)]),
                 "pull": ([(-48, -135), (-34, -215), (2, -292)], [(48, -135), (34, -215), (12, -292)]),
                 "scratch": ([(-46, -138), (-80, -30)], [(48, -130), (90, -70), (40, -8)]),
                 "offer": ([(-46, -138), (-80, -30)], [(48, -130), (108, -100), (150, -115)]),
                 "thumbs": ([(-46, -138), (-80, -30)], [(48, -130), (108, -100), (150, -120)]),
                 "brush": ([(-48, -130), (-90, -80), (-60, -40)], [(48, -130), (100, -70), (150, -30)]),
                 "lift": ([(-46, -138), (-80, -30)], [(48, -135), (72, -212), (80, -292)]),
                 "rub": ([(-48, -130), (-56, -84), (-6, -96)], [(48, -130), (56, -84), (6, -96)]),
                 "grab": ([(-48, -130), (-100, -110), (-110, -60)], [(48, -130), (150, -108), (250, -60)]),
                 "cling": ([(-48, -135), (-40, -220), (-6, -305)], [(48, -135), (40, -220), (20, -305)]),
                 "wave2": ([(-48, -130), (-100, -170), (-120, -240)], [(48, -130), (100, -170), (120, -240)]),
                 "hug2": ([(-48, -130), (-70, -80), (30, -110)], [(48, -130), (70, -84), (-30, -116)])}.get(val)
            if P:
                for pts in P:
                    stroke(smooth(pts, closed=False) if len(pts) > 2 else line(*pts), ink, LW, g)
                if val == "thumbs":
                    shape(rrect(136, -150, 30, 36, 10), WHITE, ink, 6, g)
                    shape(rrect(142, -178, 14, 34, 7), WHITE, ink, 6, g)
                return
        elif slot == "eyes" and val in ("pin", "blue"):
            for c in ((-34, -8), (34, -8)):
                shape(circle(c[0], c[1], 21), WHITE if val == "pin" else "#dff3ff", ink, 6, g)
                shape(circle(c[0], c[1], 3.2), ink, None, 0, g)
            return
        super().build_option(slot, val, g)
