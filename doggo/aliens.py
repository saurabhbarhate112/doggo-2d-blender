"""Undercover alien host: an alien on Earth in a terrible human disguise (trench coat, hat, fake mustache, glasses).
Same Character slot API as the other hosts:  eyes / brows / mouth / arms / ant (antennae) / disguise.
Local design space like Caveman: origin at the feet, ~1000 px tall at s=1, head centre ~(0, -660).
kinds: 'zorp' (green bean head, 2 big eyes) | 'blip' (teal cyclops) | 'glorb' (purple, 3 eyes) | 'stack' (3 in a coat)"""
import math
from .core import *
from .hosts import Host, tube, face_part
from .people import draw_arm, parse_arms

INK = "#111111"
WHITE = "#ffffff"
COAT, COAT_D, COAT_L = "#d9a45a", "#b07c38", "#eec07c"
HAT, HAT_D = "#5a4536", "#3e2f24"

KINDS = {
    "zorp": dict(skin="#7fdc4a", skin_d="#55b52f", eyes=2),
    "blip": dict(skin="#5fd0d8", skin_d="#3fb0ba", eyes=1),
    "glorb": dict(skin="#b78cf0", skin_d="#9466d6", eyes=3),
    "stack": dict(skin="#8fdc5a", skin_d="#6cbf3e", eyes=2),
}


class Agent(Host):
    FK = dict(L=(-70, -670), R=(70, -670), er=17, by=70, bw=34, M=(0, -548), mw=56, lw=11)
    LW = 20

    def __init__(self, parent=None, x=960, y=1000, s=0.6, flip=False, kind="zorp", eyes="dot", brows="none", mouth="smile",
                 arms="hip|hip", ant="up", disguise="full"):
        self.kind = kind
        self.k = KINDS[kind]
        o = self._root(parent, x, y, s, flip, "agent")
        LW = self.LW
        skin, skin_d = self.k["skin"], self.k["skin_d"]
        self.body = group(o, name="body")
        b = self.body
        # legs + shoes
        for sd in (-1, 1):
            tube([(sd * 50, -230), (sd * 56, -120), (sd * 60, -46)], skin, 34, b, lw=LW * 0.8)
            shape(smooth([(sd * 30, -50), (sd * 26, -10), (sd * 50, 4), (sd * 130, 2), (sd * 150, -20), (sd * 120, -52)]), "#2a2a33",
                  INK, LW * 0.8, b)
            shape(ellipse(sd * 104, -34, 18, 8), "#55556a", None, 0, b)
        # trench coat
        coat = [(-160, -470, "k"), (160, -470, "k"), (190, -330), (210, -190, "k"), (40, -170, "k"), (0, -200, "k"), (-40, -170, "k"),
                (-210, -190, "k"), (-190, -330)]
        shape(smooth(coat), COAT, INK, LW, b)
        shape(smooth([(-150, -460), (-60, -460), (-80, -300), (-170, -260), (-190, -330)]), COAT_L, None, 0, b)
        shape(smooth([(60, -470, "k"), (0, -380, "k"), (-60, -470, "k"), (-20, -476, "k"), (0, -430, "k"), (20, -476, "k")]), WHITE, INK, 6, b)
        if kind != "stack":
            shape(poly([(-8, -440), (8, -440), (14, -360), (0, -340), (-14, -360)]), "#c0392b", INK, 5, b)
        for sd in (-1, 1):
            shape(poly([(sd * 60, -470), (sd * 4, -380), (sd * 40, -330), (sd * 110, -460)]), COAT_D, INK, 7, b)
        for sd in (-1, 1):
            shape(smooth([(sd * 40, -476, "k"), (sd * 150, -500, "k"), (sd * 172, -440), (sd * 120, -452)]), COAT_L, INK, 7, b)
            shape(rrect(sd * 140 - 42, -240, 84, 52, 10), COAT_D, INK, 6, b)
            stroke(line((sd * 140 - 34, -226), (sd * 140 + 34, -226)), COAT_L, 5, b)
        shape(rect(-200, -300, 400, 34), COAT_D, INK, 8, b)
        shape(rrect(-26, -306, 52, 46, 8), "#e0a526", INK, 6, b)
        for yy in (-250, -210):
            for sd in (-1, 1):
                shape(circle(sd * 40, yy, 9), "#6b4a2a", INK, 4, b)
        stroke(line((0, -264), (0, -200)), INK, 6, b)
        if kind == "stack":
            self._stack_body(b)
        # head
        self.head = group(o, 0, -470, name="head")
        h = group(self.head, 0, 470)
        self.hd = h
        if kind == "blip":
            hp = smooth([(-170, -560), (-190, -700), (-120, -830), (0, -870), (120, -830), (190, -700), (170, -560), (90, -490), (0, -478),
                         (-90, -490)])
        elif kind == "glorb":
            hp = smooth([(-190, -580), (-200, -720), (-150, -840), (-40, -880), (60, -870), (170, -800), (205, -680), (180, -560),
                         (90, -490), (0, -480), (-100, -500)])
        else:
            hp = smooth([(-150, -560), (-200, -680), (-190, -800), (-110, -880), (0, -900), (110, -880), (190, -800), (200, -680),
                         (150, -560), (70, -496), (0, -484), (-70, -496)])
        self._ant_parent = h
        self._init_slots({"ant": (h, ant)})
        shape(hp, skin, INK, LW, h)
        if kind == "zorp":
            shape(smooth([(190, -760), (196, -680), (150, -566), (70, -502), (0, -490), (90, -540), (150, -620), (176, -700)]),
                  self.k["skin_d"], None, 0, h)
        shape(smooth([(-120, -840), (-60, -880), (20, -884), (-40, -856), (-110, -800)]), mix(skin, WHITE, 0.45), None, 0, h)
        for sd in (-1, 1):
            shape(ellipse(sd * 120, -566, 26, 14), "#ff8fb1", None, 0, h, alpha=0.5)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})
        self._init_slots({"disguise": (h, disguise)})
        self._init_slots({"arms": (o, arms)})

    # -------------------------------------------------------------- 3 aliens stacked in one coat
    def _stack_body(self, b):
        skin = self.k["skin"]
        shape(smooth([(-40, -170, "k"), (0, -200, "k"), (40, -170, "k"), (30, -120), (-30, -120)]), "#141428", None, 0, b)
        for (x, y) in ((-6, -150),):
            g = group(b, x, y)
            shape(ellipse(0, 0, 44, 40), skin, INK, 8, g)
            shape(ellipse(-14, -4, 13, 17), INK, None, 0, g)
            shape(ellipse(14, -4, 13, 17), INK, None, 0, g)
            shape(circle(-18, -10, 4), WHITE, None, 0, g)
            shape(circle(10, -10, 4), WHITE, None, 0, g)

    # -------------------------------------------------------------- slots
    def build_option(self, slot, val, g):
        skin = self.k["skin"]
        if slot == "ant":
            if self.kind == "blip":
                tops = {"up": [(0, -1000)], "droop": [(70, -900)], "zap": [(0, -1010)]}
                base = [(0, -866)]
            else:
                tops = {"up": [(-150, -1040), (150, -1040)], "droop": [(-230, -900), (230, -900)], "zap": [(-160, -1060), (160, -1060)]}
                base = [(-70, -880), (70, -880)]
            for (bx, by), (tx, ty) in zip(base, tops.get(val, tops["up"])):
                mid = ((bx + tx) / 2 + (30 if tx > bx else -30), (by + ty) / 2)
                stroke(smooth([(bx, by), mid, (tx, ty)], closed=False), INK, 14, g)
                stroke(smooth([(bx, by), mid, (tx, ty)], closed=False), self.k["skin_d"], 7, g)
                shape(circle(tx, ty, 26), "#ffe066" if val != "droop" else "#e8d080", INK, 8, g)
                shape(circle(tx - 8, ty - 8, 8), WHITE, None, 0, g)
                if val == "zap":
                    for a in (-50, 0, 50):
                        ra = math.radians(a - 90)
                        stroke(line((tx + math.cos(ra) * 40, ty + math.sin(ra) * 40), (tx + math.cos(ra) * 70, ty + math.sin(ra) * 70)),
                               "#ffe066", 8, g)
            return
        if slot == "eyes":
            self._eyes(val, g)
            return
        if slot == "disguise":
            self._disguise(val, g)
            return
        if slot == "arms":
            l, r = parse_arms(val)
            for side, pose in ((-1, l), (1, r)):
                draw_arm(g, pose, side, COAT, skin, w=50, lw=self.LW * 0.8, hand_r=30)
            return
        if slot == "mouth":
            face_part(slot, val, g, self.FK)
            return
        if slot == "brows":
            B = {"soft": [(-30, 0), (0, -8), (30, 0)], "raised": [(-30, 4), (0, -14), (30, 2)],
                 "angry": [(-30, -12), (0, -2), (30, 12)], "worried": [(-30, 12), (0, -2), (30, -10)],
                 "smug": [(-30, -2), (0, -6), (30, 6)]}.get(val)
            if B is None:
                return
            for sd in (-1, 1):
                pts = [(sd * 78 + sd * x, -770 + y) for x, y in B]
                stroke(smooth(pts, closed=False), "#2f6b1e", 18, g)
            return
        super().build_option(slot, val, g)

    def _eye_centres(self):
        n = self.k["eyes"]
        if n == 1:
            return [(0, -690, 92)]
        if n == 3:
            return [(-80, -660, 52), (80, -660, 52), (0, -790, 44)]
        return [(-78, -680, 62), (78, -680, 62)]

    def _eyes(self, val, g):
        for (cx, cy, r) in self._eye_centres():
            tilt = -18 if cx < 0 else (18 if cx > 0 else 0)
            if val in ("dot", "wide", "half", "side", "shock"):
                rx, ry = r * (0.8 if self.k["eyes"] != 1 else 1.0), r * 1.1
                if val == "wide":
                    rx, ry = rx * 1.15, ry * 1.15
                shape(ellipse(cx, cy, rx, ry, rot=tilt), "#141428" if val != "shock" else WHITE, INK, 8, g)
                if val == "shock":
                    shape(circle(cx, cy, r * 0.18), INK, None, 0, g)
                else:
                    ox = r * 0.25 if val == "side" else 0
                    shape(ellipse(cx - r * 0.25 + ox, cy - r * 0.35, r * 0.28, r * 0.22, rot=tilt), WHITE, None, 0, g)
                    shape(circle(cx + r * 0.25 + ox, cy + r * 0.3, r * 0.1), WHITE, None, 0, g, alpha=0.8)
                if val == "half":
                    shape(path(f"M{cx - rx - 6},{cy} A{rx + 6},{ry + 6} 0 0 1 {cx + rx + 6},{cy} Z"), self.k["skin"], INK, 8, g)
            elif val in ("closed", "happy"):
                sgn = -1 if val == "happy" else 1
                stroke(smooth([(cx - r * 0.7, cy), (cx, cy + sgn * r * 0.45), (cx + r * 0.7, cy)], closed=False), INK, 12, g)
            elif val == "dead":
                for a, b_ in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
                    stroke(line((cx + a[0] * r * 0.5, cy + a[1] * r * 0.5), (cx + b_[0] * r * 0.5, cy + b_[1] * r * 0.5)), INK, 12, g)
            elif val == "spiral":
                pts = [(cx + math.cos(a / 3) * a * r / 26, cy + math.sin(a / 3) * a * r / 26) for a in range(0, 26)]
                stroke(smooth(pts, closed=False), INK, 8, g)
            elif val == "stars":
                pts = []
                for k in range(10):
                    a = math.radians(-90 + k * 36)
                    rr = r * (0.8 if k % 2 == 0 else 0.35)
                    pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
                shape(poly(pts), "#ffd23a", INK, 6, g)

    def _disguise(self, val, g):
        """full | nomust (mustache gone) | flip (mustache upside down) | glasses (no hat) | none"""
        if val == "none":
            return
        n = self.k["eyes"]
        my = -590
        must = [(0, my - 10), (-40, my - 22), (-96, my - 6), (-120, my + 22), (-70, my + 14), (-30, my + 22), (0, my + 8), (30, my + 22),
                (70, my + 14), (120, my + 22), (96, my - 6), (40, my - 22)]
        if val == "flip":
            must = [(x, 2 * my - y + 4) for x, y in must]
        if val in ("full", "flip", "glasses"):
            shape(smooth(must), "#2a1d16", INK, 6, g)
        if val in ("full", "flip", "nomust", "glasses"):
            if n == 1:
                shape(circle(0, -690, 122), "#dff3ff", None, 0, g, alpha=0.22)
                shape(circle(0, -690, 122), None, "#1a1a22", 14, g)
                stroke(line((-70, -760), (-30, -776)), WHITE, 8, g, alpha=0.8)
                stroke(line((-120, -700), (-200, -720)), INK, 10, g)
                stroke(line((120, -700), (200, -720)), INK, 10, g)
            else:
                ey = -680 if n == 2 else -660
                for sd in (-1, 1):
                    shape(rrect(sd * 78 - 62, ey - 46, 124, 100, 34), "#dff3ff", None, 0, g, alpha=0.1)
                    shape(rrect(sd * 78 - 62, ey - 46, 124, 100, 34), None, "#1a1a22", 13, g)
                    stroke(line((sd * 78 - 30, ey - 26), (sd * 78 - 6, ey - 34)), WHITE, 7, g, alpha=0.8)
                stroke(line((-20, ey - 6), (20, ey - 6)), INK, 9, g)
                for sd in (-1, 1):
                    stroke(line((sd * 136, ey - 10), (sd * 196, ey - 26)), INK, 9, g)
                shape(smooth([(-18, ey + 10), (0, ey - 10), (18, ey + 10), (24, ey + 70), (0, ey + 84), (-24, ey + 70)]), "#f2b38f", INK, 7,
                      g)
        if val in ("full", "flip", "nomust"):
            hy = -860 if self.kind != "blip" else -840
            shape(smooth([(-230, hy + 20, "k"), (-150, hy - 4), (150, hy - 4), (230, hy + 20, "k"), (150, hy + 36), (-150, hy + 36)]), HAT,
                  INK, 10, g)
            shape(smooth([(-140, hy, "k"), (-130, hy - 120), (-60, hy - 150), (0, hy - 130), (60, hy - 150), (130, hy - 120), (140, hy, "k")]),
                  HAT, INK, 10, g)
            shape(rect(-136, hy - 40, 272, 36), HAT_D, INK, 6, g)
            stroke(smooth([(-90, hy - 120), (-40, hy - 140)], closed=False), "#7a604c", 8, g)


def mustache(parent=None, x=0, y=0, s=1.0, rot=0):
    """the fake mustache as a loose prop (it falls off)"""
    g = group(parent, x, y, rot=rot, s=s)
    shape(smooth([(0, -10), (-40, -22), (-96, -6), (-120, 22), (-70, 14), (-30, 22), (0, 8), (30, 22), (70, 14), (120, 22), (96, -6),
                  (40, -22)]), "#2a1d16", INK, 6, g)
    return g
