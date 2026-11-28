"""Cute Agent Zorp (v3): chibi alien in a tiny trench coat. No mustache / fake nose.
Slots: eyes | brows | mouth | arms ('left|right' pose names from people.POSES) | ant (up/droop/zap/heart) | outfit (hat/glasses/none)
Local design space: origin at the feet, ~900 px tall at s=1, head centre (0, -600), shoulders (+-112, -330)."""
import math
from .core import *
from .chars import Character
from .people import POSES, parse_arms
from .hosts import face_part, tube

INK = "#111111"
WHITE = "#ffffff"
SKIN, SKIN_D, SKIN_L = "#86e35a", "#5fc23a", "#c9f7a8"
COAT, COAT_D, COAT_L = "#f0b25c", "#c98a38", "#ffd08a"
HAT, HAT_D = "#6a4f3c", "#4a3628"
EYE = "#1c1c3e"

GRUG_SHOULDER = (150, -436)
SHOULDER = (112, -330)
ARM_K = 0.62


def _map(p, side):
    """map a people.POSES point (Grug space) to Zorp arm space"""
    return (side * (SHOULDER[0] + (p[0] - GRUG_SHOULDER[0]) * ARM_K), SHOULDER[1] + (p[1] - GRUG_SHOULDER[1]) * ARM_K)


def hand_at(pose, side=1):
    """local (x, y) at s=1 of the hand for a pose"""
    return _map(POSES[pose][1], side)


class Zorp(Character):
    FK = dict(L=(-96, -600), R=(96, -600), er=17, by=0, bw=26, M=(0, -500), mw=40, lw=10)
    LW = 18

    def __init__(self, parent=None, x=960, y=1000, s=0.7, flip=False, eyes="dot", brows="none", mouth="smile", arms="hip|hip",
                 ant="none", outfit="both"):
        self.slot_parent = {}
        self.root = group(parent, x, y, s=(-s if flip else s, s), name="zorp")
        o = self.root
        LW = self.LW
        self.body = group(o, name="body")
        b = self.body
        for sd in (-1, 1):
            tube([(sd * 44, -150), (sd * 46, -70)], SKIN, 40, b, lw=LW * 0.8)
            shape(smooth([(sd * 18, -76), (sd * 14, -18), (sd * 40, 4), (sd * 104, 2), (sd * 118, -30), (sd * 92, -70)]), "#3a3a52",
                  INK, LW * 0.8, b)
            shape(ellipse(sd * 76, -48, 18, 9), "#6a6a8a", None, 0, b)
        coat = [(-120, -360, "k"), (120, -360, "k"), (150, -250), (162, -150, "k"), (20, -136, "k"), (0, -160, "k"), (-20, -136, "k"),
                (-162, -150, "k"), (-150, -250)]
        shape(smooth(coat), COAT, INK, LW, b)
        shape(smooth([(-112, -350), (-40, -350), (-56, -230), (-140, -200), (-150, -250)]), COAT_L, None, 0, b)
        shape(smooth([(150, -250), (160, -160, "k"), (70, -150, "k"), (110, -220)]), COAT_D, None, 0, b)
        for sd in (-1, 1):
            shape(poly([(sd * 44, -362), (sd * 6, -292), (sd * 34, -250), (sd * 92, -350)]), COAT_D, INK, 7, b)
        shape(rect(-156, -232, 312, 30), COAT_D, INK, 7, b)
        shape(rrect(-22, -238, 44, 42, 8), "#ffd23a", INK, 5, b)
        for yy in (-186, -158):
            for sd in (-1, 1):
                shape(circle(sd * 34, yy, 8), "#7a5030", INK, 4, b)
        # bow tie
        shape(poly([(0, -346), (-46, -370), (-46, -320)]), "#ff4a6a", INK, 6, b)
        shape(poly([(0, -346), (46, -370), (46, -320)]), "#ff4a6a", INK, 6, b)
        shape(circle(0, -346, 12), "#ff7a90", INK, 5, b)
        # head
        self.head = group(o, 0, -360, name="head")
        h = group(self.head, 0, 360)
        self._init_slots({"ant": (h, ant)})
        head = smooth([(-262, -600), (-240, -720), (-150, -810), (0, -840), (150, -810), (240, -720), (262, -600), (230, -480),
                       (130, -400), (0, -378), (-130, -400), (-230, -480)])
        shape(head, SKIN, INK, LW, h)
        shape(smooth([(262, -600), (230, -480), (130, -400), (0, -378), (110, -430), (200, -520), (240, -620)]), SKIN_D, None, 0, h)
        shape(smooth([(-200, -720), (-130, -790), (-30, -812), (-90, -780), (-170, -700)]), SKIN_L, None, 0, h)
        shape(circle(-150, -760, 14), WHITE, None, 0, h, alpha=0.8)
        for sd in (-1, 1):
            shape(ellipse(sd * 168, -510, 42, 24), "#ff8fb1", None, 0, h, alpha=0.7)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})
        self._init_slots({"outfit": (h, outfit)})
        self._init_slots({"arms": (o, arms)})

    # ------------------------------------------------------------ slots
    def build_option(self, slot, val, g):
        if slot == "ant":
            if val == "none":
                return
            tops = {"up": [(-120, -960), (120, -960)], "droop": [(-230, -830), (230, -830)], "zap": [(-130, -980), (130, -980)],
                    "heart": [(-120, -960), (120, -960)]}.get(val, [(-120, -960), (120, -960)])
            for (bx, by), (tx, ty) in zip([(-70, -820), (70, -820)], tops):
                mid = ((bx + tx) / 2 + (-24 if tx < 0 else 24), (by + ty) / 2 + 10)
                stroke(smooth([(bx, by), mid, (tx, ty)], closed=False), INK, 16, g)
                stroke(smooth([(bx, by), mid, (tx, ty)], closed=False), SKIN_D, 8, g)
                if val == "heart":
                    shape(path(f"M{tx},{ty + 22} C{tx - 50},{ty - 10} {tx - 22},{ty - 46} {tx},{ty - 22} "
                               f"C{tx + 22},{ty - 46} {tx + 50},{ty - 10} {tx},{ty + 22} Z"), "#ff5a8a", INK, 6, g)
                else:
                    shape(circle(tx, ty, 28), "#ffd84a" if val != "droop" else "#e8cf80", INK, 7, g)
                    shape(circle(tx - 9, ty - 9, 9), WHITE, None, 0, g)
                if val == "zap":
                    for a in (-55, 0, 55):
                        ra = math.radians(a - 90)
                        stroke(line((tx + math.cos(ra) * 44, ty + math.sin(ra) * 44), (tx + math.cos(ra) * 74, ty + math.sin(ra) * 74)),
                               "#ffd84a", 9, g)
            return
        if slot == "eyes":
            self._eyes(val, g)
            return
        if slot == "brows":
            B = {"soft": [(-26, 2), (0, -6), (26, 2)], "raised": [(-26, 6), (0, -12), (26, 4)], "angry": [(-26, 12), (0, -2), (26, -12)],
                 "worried": [(-26, -12), (0, -4), (26, 10)], "smug": [(-26, -2), (0, -6), (26, 6)]}.get(val)
            if B:
                for sd in (-1, 1):
                    stroke(smooth([(sd * 96 + sd * x, -712 + y) for x, y in B], closed=False), "#2f7a1e", 16, g)
            return
        if slot == "mouth":
            face_part(slot, val, g, self.FK)
            return
        if slot == "outfit":
            self._outfit(val, g)
            return
        if slot == "arms":
            l, r = parse_arms(val)
            for side, pose in ((-1, l), (1, r)):
                self._arm(g, pose, side)

    def _eyes(self, val, g):
        for sd in (-1, 1):
            cx, cy = sd * 96, -600
            rx, ry = 58, 74
            if val in ("dot", "wide", "half", "side", "sparkle", "teary"):
                if val == "wide":
                    rx, ry = 66, 84
                shape(ellipse(cx, cy, rx, ry), EYE, INK, 8, g)
                shape(ellipse(cx, cy + ry * 0.45, rx * 0.7, ry * 0.3), "#3a4aa8", None, 0, g, alpha=0.8)
                ox = 18 if val == "side" else 0
                if val == "sparkle":
                    for (px, py, r) in ((-18, -26, 22), (20, 22, 10)):
                        pts = []
                        for k in range(8):
                            a = math.radians(-90 + k * 45)
                            rr = r if k % 2 == 0 else r * 0.4
                            pts.append((cx + px + ox + math.cos(a) * rr, cy + py + math.sin(a) * rr))
                        shape(poly(pts), WHITE, None, 0, g)
                else:
                    shape(circle(cx - 18 + ox, cy - 26, 22), WHITE, None, 0, g)
                    shape(circle(cx + 20 + ox, cy + 22, 10), WHITE, None, 0, g)
                if val == "half":
                    shape(path(f"M{cx - rx - 8},{cy - 6} A{rx + 8},{ry + 8} 0 0 1 {cx + rx + 8},{cy - 6} Z"), SKIN, INK, 8, g)
                if val == "teary":
                    shape(path(f"M{cx + sd * 10},{cy + ry - 6} q-22,40 0,56 q22,-16 0,-56 Z"), "#7cc4f5", INK, 4, g)
            elif val in ("happy", "closed"):
                sgn = -1 if val == "happy" else 1
                stroke(smooth([(cx - 44, cy + 6), (cx, cy + 6 + sgn * 34), (cx + 44, cy + 6)], closed=False), INK, 13, g)
            elif val == "shock":
                shape(ellipse(cx, cy, 64, 80), WHITE, INK, 8, g)
                shape(circle(cx, cy, 12), INK, None, 0, g)
            elif val == "dead":
                for a, b_ in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
                    stroke(line((cx + a[0] * 30, cy + a[1] * 30), (cx + b_[0] * 30, cy + b_[1] * 30)), INK, 13, g)
            elif val == "spiral":
                pts = [(cx + math.cos(a / 3) * a * 2.2, cy + math.sin(a / 3) * a * 2.2) for a in range(0, 26)]
                stroke(smooth(pts, closed=False), INK, 9, g)
            elif val == "twitch":
                stroke(line((cx - 44, cy), (cx + 44, cy - sd * 10)), INK, 13, g)

    def _outfit(self, val, g):
        if val in ("hat", "both"):
            hy = -772                     # brim sits snugly on the crown of the head, level
            hg = group(g)
            shape(smooth([(-150, hy - 8), (-60, hy - 150), (60, hy - 150), (150, hy - 8)]), HAT, INK, 9, hg)
            shape(smooth([(-150, hy - 8, "k"), (-140, hy - 118), (-80, hy - 160), (0, hy - 140), (80, hy - 160), (140, hy - 118),
                          (150, hy - 8, "k")]), HAT, INK, 9, hg)
            shape(smooth([(-120, hy - 110), (-80, hy - 146), (-10, hy - 132), (-60, hy - 118)]), "#8a6a50", None, 0, hg)
            shape(rect(-148, hy - 48, 296, 38), "#ff4a6a", INK, 6, hg)
            shape(smooth([(-250, hy + 10, "k"), (-170, hy - 14), (170, hy - 14), (250, hy + 10, "k"), (170, hy + 28), (-170, hy + 28)]),
                  HAT, INK, 9, hg)
            stroke(smooth([(-200, hy + 4), (-120, hy - 6), (-40, hy - 8)], closed=False), "#8a6a50", 6, hg)
        if val in ("glasses", "both"):
            for sd in (-1, 1):
                shape(circle(sd * 96, -600, 86), "#dff3ff", None, 0, g, alpha=0.08)
                shape(circle(sd * 96, -600, 86), None, "#2a2a3a", 11, g)
            stroke(smooth([(-12, -606), (0, -616), (12, -606)], closed=False), "#2a2a3a", 10, g)

    def _arm(self, g, pose, side):
        if pose in ("none", None):
            return
        e, hnd, kind = POSES[pose]
        S = (side * SHOULDER[0], SHOULDER[1])
        E, H = _map(e, side), _map(hnd, side)
        tube([S, E, H], COAT, 40, g, lw=self.LW * 0.8)
        shape(circle(H[0], H[1], 34), SKIN, INK, self.LW * 0.8, g)
        shape(circle(H[0] - 10, H[1] - 10, 10), SKIN_L, None, 0, g)
        if kind == "thumb":
            shape(rrect(H[0] - 12, H[1] - 70, 24, 50, 12), SKIN, INK, 7, g)
        elif kind == "point":
            d = (H[0] - E[0], H[1] - E[1])
            L = math.hypot(*d) or 1
            tip = (H[0] + d[0] / L * 56, H[1] + d[1] / L * 56)
            stroke(line(H, tip), INK, 26, g)
            stroke(line(H, tip), SKIN, 14, g)
