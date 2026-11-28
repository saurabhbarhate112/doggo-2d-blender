"""Costumed cartoon people sharing Grug's proportions (feet at 0, ~1000 px tall, shoulders at (+-150, -436)),
so they share one arm-pose vocabulary.  Arms: 'pose' or 'left|right', e.g. arms='hip|wave'.

poses: rest hip up wave point present shrug sign hold nose think facepalm thumbs clap pray cover write fist
       chest (hand on chest)  scratch (head scratch)  none
"""
import math
from .core import *
from .hosts import Host, face_part, tube, blob, INK, WHITE, MOUTH, TONGUE, BLUSH, leopard_spots

SHOULDER = (150, -436)
# right-arm (screen right) elbow + hand in absolute local coords; left arm = mirrored
POSES = {
    "rest": ((205, -330), (200, -232), "fist"),
    "hip": ((250, -340), (176, -262), "fist"),
    "up": ((260, -540), (272, -690), "fist"),
    "wave": ((255, -560), (300, -690), "palm"),
    "point": ((280, -430), (395, -440), "point"),
    "present": ((260, -396), (350, -386), "palm"),
    "shrug": ((260, -360), (330, -430), "palm"),
    "sign": ((290, -500), (330, -650), "fist"),
    "hold": ((220, -330), (70, -345), "fist"),
    "nose": ((250, -520), (55, -628), "fist"),
    "think": ((230, -440), (80, -525), "fist"),
    "facepalm": ((260, -560), (70, -690), "palm"),
    "thumbs": ((270, -420), (345, -480), "thumb"),
    "clap": ((230, -380), (30, -430), "palm"),
    "pray": ((210, -380), (18, -470), "palm"),
    "cover": ((250, -480), (40, -560), "palm"),
    "write": ((240, -330), (300, -300), "fist"),
    "fist": ((250, -520), (240, -640), "fist"),
    "chest": ((230, -330), (60, -400), "palm"),
    "scratch": ((270, -620), (170, -820), "fist"),
    "out": ((280, -470), (400, -500), "palm"),
}


def hand_pos(pose, side=1):
    e, h, _ = POSES[pose]
    return (side * h[0], h[1])


def draw_arm(g, pose, side, sleeve, skin, w=46, lw=17, hand_r=33):
    if pose in ("none", None):
        return
    e, h, kind = POSES[pose]
    S = (side * SHOULDER[0], SHOULDER[1])
    E = (side * e[0], e[1])
    H = (side * h[0], h[1])
    tube([S, E, H], sleeve, w, g, lw=lw)
    if kind == "palm":
        dx, dy = H[0] - E[0], H[1] - E[1]
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L
        shape(ellipse(H[0] + ux * 8, H[1] + uy * 8, hand_r * 0.95, hand_r * 1.12,
                      rot=math.degrees(math.atan2(uy, ux)) + 90), skin, INK, lw, g)
        for k in (-1, 0, 1):
            px, py = -uy, ux
            a = (H[0] + ux * 30 + px * k * 13, H[1] + uy * 30 + py * k * 13)
            b = (a[0] + ux * 16, a[1] + uy * 16)
            stroke(line(a, b), INK, 5, g)
    else:
        shape(circle(*H, hand_r), skin, INK, lw, g)
        if kind == "point":
            F = (H[0] + side * 62, H[1] - 4)
            tube([(H[0] + side * 18, H[1] - 4), F], skin, 18, g, lw=lw * 0.6)
            shape(circle(*H, hand_r - lw * 0.5), skin, None, 0, g)
        elif kind == "thumb":
            shape(circle(*H, hand_r - lw * 0.5), skin, None, 0, g)
            for k in range(3):
                yy = H[1] - 6 + k * 13
                stroke(line((H[0] - side * 4, yy), (H[0] + side * 22, yy)), INK, 4, g)
            T0 = (H[0] - side * 14, H[1] - 18)
            T_ = (H[0] - side * 24, H[1] - 66)
            tube([T0, T_], skin, 30, g, lw=lw * 0.6)
            shape(ellipse(T_[0], T_[1] + 4, 9, 6), "#f7e3d6", None, 0, g)
        stroke(smooth([(H[0] - side * 14, H[1] - 6), (H[0] - side * 2, H[1] + 6), (H[0] + side * 12, H[1] + 2)], closed=False),
               INK, 5, g)
    if pose == "wave":
        for k in (0, 1):
            r = 70 + k * 26
            stroke(smooth([(H[0] + side * r * math.cos(a), H[1] - 10 - r * math.sin(a))
                           for a in (0.5, 0.9, 1.3)], closed=False), INK, 6, g)


def parse_arms(arms):
    if arms is None:
        return ("none", "none")
    if "|" in arms:
        l, r = arms.split("|")
        return l, r
    return arms, arms


SKINS = {"light": "#f6cfae", "tan": "#e5b08a", "brown": "#b97a52", "dark": "#7d4f33", "pale": "#fde3cf"}


class Person(Host):
    """Generic costumed person.
    outfit: toga chiton robe doublet tunic overalls suit labcoat hazmat dress armor tweed
    hat:    none laurel scholar emperor turban tophat tudor helmet straw beret crown hood chef
    hair:   none short bald long bun curly side       beard: none full long goatee moustache stubble"""
    FK = dict(L=(-58, -690), R=(58, -690), er=15, by=48, bw=30, M=(0, -606), mw=52, lw=10)
    LW = 18

    def __init__(self, parent=None, x=960, y=1000, s=0.6, flip=False, outfit="tunic", color="#5b8def", color2="#ffffff",
                 skin="light", hair="short", hair_col="#4a2f1f", beard="none", beard_col=None, hat="none", hat_col=None,
                 chubby=False, eyes="dot", brows="soft", mouth="smile", arms="rest", legs="stand", blush=True):
        o = self._root(parent, x, y, s, flip, "person")
        self.outfit, self.col, self.col2 = outfit, color, color2
        self.skin = SKINS.get(skin, skin)
        self.chubby = chubby
        self.hair, self.hair_col = hair, hair_col
        self.beard, self.beard_col = beard, beard_col or hair_col
        self.hat, self.hat_col = hat, hat_col
        LW = self.LW
        self.body = b = group(o, name="body")
        self._legs(b, legs)
        self._torso(b)
        self.arms_g = group(o, name="arms")
        self._init_slots({"arms": (self.arms_g, arms)})
        self.head = group(o, 0, -500, name="head")
        h = group(self.head, 0, 500)
        self.h = h
        self._hair_back(h)
        sk = self.skin
        if self.hat != "hazmat":
            for sd in (-1, 1):
                shape(ellipse(sd * 168, -680, 26, 38), sk, INK, LW * 0.8, h)
        head = smooth([(-170, -690), (-158, -790), (-96, -846), (0, -862), (96, -846), (158, -790), (170, -690),
                       (156, -600), (104, -532), (0, -510), (-104, -532), (-156, -600)])
        shape(head, sk, INK, LW, h)
        if blush:
            for sd in (-1, 1):
                shape(ellipse(sd * 108, -626, 26, 15), BLUSH, None, 0, h, alpha=0.4)
        self._beard(h)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})
        shape(ellipse(0, -648, 20, 16), mix(sk, "#c97a5a", 0.35), INK, 9, self.face)
        if self.beard == "moustache":
            shape(smooth([(0, -632), (-40, -640), (-92, -628), (-128, -650, "k"), (-100, -606), (-40, -606), (0, -618),
                          (40, -606), (100, -606), (128, -650, "k"), (92, -628), (40, -640)]), self.beard_col, INK, 8, h)
        self._hair_front(h)
        self._hat(h)

    # ------------------------------------------------------------ body parts
    def _legs(self, b, legs):
        LW = self.LW
        long_robe = self.outfit in ("robe", "dress", "toga")
        leg_col = {"doublet": "#f4f0e6", "tunic": "#6b4a2f", "overalls": "#3d63b0", "suit": "#2c2c34", "labcoat": "#3b4d73",
                   "hazmat": "#f2c230", "armor": "#a9b2bd", "tweed": "#5a4a3a", "chiton": self.skin}.get(self.outfit, self.skin)
        shoe = {"suit": "#141414", "doublet": "#3a2a20", "armor": "#7d8792", "hazmat": "#3a3a3a", "overalls": "#5b3a22",
                "labcoat": "#202020", "tweed": "#3a2618", "dress": "#c43a50"}.get(self.outfit, "#8a5a32")
        if legs == "sit":
            for sd in (-1, 1):
                tube([(sd * 72, -220), (sd * 200, -200), (sd * 210, -60)], leg_col, 52, b, lw=LW * 0.85)
                shape(ellipse(sd * 240, -34, 62, 30), shoe, INK, LW * 0.8, b)
            return
        if legs == "none":
            return
        if not long_robe or self.outfit == "toga":
            for sd in (-1, 1):
                tube([(sd * 70, -220), (sd * 76, -120), (sd * 80, -48)], leg_col, 52, b, lw=LW * 0.85)
        for sd in (-1, 1):
            if self.outfit in ("toga", "chiton"):
                shape(smooth([(sd * 50, -50), (sd * 50, -6), (sd * 150, 2), (sd * 158, -24), (sd * 110, -50)]), self.skin, INK, 12, b)
                stroke(line((sd * 56, -40), (sd * 130, -20)), "#8a5a32", 9, b)
            else:
                shape(smooth([(sd * 46, -60), (sd * 44, -8), (sd * 150, 2), (sd * 164, -26), (sd * 120, -60)]), shoe, INK, 12, b)

    def _torso(self, b):
        LW = self.LW
        oc, c2 = self.outfit, self.col2
        col = self.col
        bw = 210 if self.chubby else 168
        if oc == "toga":
            body = smooth([(-150, -470), (150, -470), (bw + 10, -340), (bw, -200), (150, -110, "k"), (-150, -110, "k"),
                           (-bw, -200), (-bw - 10, -340)])
            shape(body, col, INK, LW, b)
            stroke(smooth([(130, -470), (40, -360), (-80, -250), (-150, -140)], closed=False), INK, 30, b)
            stroke(smooth([(130, -470), (40, -360), (-80, -250), (-150, -140)], closed=False), c2, 18, b)
            for k in range(4):
                stroke(smooth([(-120 + k * 70, -300 + k * 10), (-90 + k * 70, -180), (-100 + k * 70, -120)], closed=False),
                       mix(col, INK, 0.18), 6, b)
            stroke(line((-150, -110), (150, -110)), c2, 14, b)
        elif oc == "chiton":
            body = smooth([(-150, -470), (150, -470), (bw, -330), (bw - 4, -170, "k"), (-bw + 4, -170, "k"), (-bw, -330)])
            shape(body, col, INK, LW, b)
            tube([(-bw + 6, -300), (0, -292), (bw - 6, -300)], c2, 16, b, lw=5)
            for x_ in (-80, 0, 80):
                stroke(line((x_, -280), (x_ * 1.1, -180)), mix(col, INK, 0.15), 6, b)
        elif oc in ("robe", "dress"):
            hem = -30 if oc == "robe" else -120
            body = smooth([(-150, -470), (150, -470), (bw, -330), (bw + 40, hem, "k"), (-bw - 40, hem, "k"), (-bw, -330)])
            shape(body, col, INK, LW, b)
            if oc == "robe":
                stroke(line((0, -470), (0, hem)), mix(col, INK, 0.25), 8, b)
                tube([(-bw + 4, -300), (0, -290), (bw - 4, -300)], c2, 26, b, lw=6)
                stroke(smooth([(-40, -470), (0, -400), (40, -470)], closed=False), c2, 12, b)
            else:
                for (x_, y_) in ((-80, -380), (40, -330), (110, -240), (-60, -200), (0, -280), (-130, -260), (90, -400)):
                    shape(circle(x_, y_, 16), c2, None, 0, b)
                shape(smooth([(-40, -470), (0, -420), (40, -470)]), WHITE, INK, 8, b)
        elif oc == "doublet":   # Tudor: puffed shoulders, fur collar, gold chain
            body = smooth([(-200, -470), (200, -470), (bw + 40, -300), (bw + 20, -150, "k"), (-bw - 20, -150, "k"), (-bw - 40, -300)])
            shape(body, col, INK, LW, b)
            for x_ in (-120, -60, 0, 60, 120):
                stroke(line((x_, -440), (x_ * 1.1, -170)), c2, 8, b)
            shape(smooth([(-230, -500), (-80, -480), (-60, -300), (-120, -260), (-230, -330)]), "#6b4a2f", INK, LW * 0.8, b)
            shape(smooth([(230, -500), (80, -480), (60, -300), (120, -260), (230, -330)]), "#6b4a2f", INK, LW * 0.8, b)
            stroke(smooth([(-90, -470), (0, -360), (90, -470)], closed=False), "#e8b83a", 12, b)
            shape(circle(0, -350, 22), "#e8b83a", INK, 6, b)
        elif oc == "tunic":
            body = smooth([(-150, -470), (150, -470), (bw, -330), (bw, -170, "k"), (-bw, -170, "k"), (-bw, -330)])
            shape(body, col, INK, LW, b)
            tube([(-bw, -270), (0, -262), (bw, -270)], "#6b4a2f", 16, b, lw=5)
            stroke(smooth([(-40, -470), (0, -420), (40, -470)], closed=False), INK, 6, b)
        elif oc == "overalls":
            body = smooth([(-150, -470), (150, -470), (bw, -330), (bw, -170, "k"), (-bw, -170, "k"), (-bw, -330)])
            shape(body, col, INK, LW, b)
            for x_ in range(-140, 160, 46):
                stroke(line((x_, -468), (x_, -180)), mix(col, INK, 0.25), 5, b)
            shape(smooth([(-110, -360, "k"), (110, -360, "k"), (bw - 6, -170, "k"), (-bw + 6, -170, "k")]), "#3d63b0", INK, 12, b)
            for sd in (-1, 1):
                stroke(line((sd * 90, -470), (sd * 90, -360)), "#3d63b0", 26, b)
                shape(circle(sd * 90, -372, 10), "#f2c230", INK, 4, b)
        elif oc in ("suit", "tweed", "labcoat"):
            body = smooth([(-150, -470), (150, -470), (bw, -330), (bw, -150, "k"), (-bw, -150, "k"), (-bw, -330)])
            shape(body, col, INK, LW, b)
            shape(poly([(-60, -470), (60, -470), (0, -330)]), c2, INK, 8, b)
            stroke(line((-60, -470), (-10, -300)), mix(col, INK, 0.35), 8, b)
            stroke(line((60, -470), (10, -300)), mix(col, INK, 0.35), 8, b)
            if oc == "suit":
                shape(poly([(-34, -462), (0, -446), (34, -462), (34, -430), (0, -446), (-34, -430)]), "#141414", None, 0, b)
            if oc == "labcoat":
                shape(rrect(70, -380, 70, 60, 8), mix(col, INK, 0.08), INK, 6, b)
                for k, cc in enumerate(("#3a6bd9", "#e8302a")):
                    stroke(line((86 + k * 18, -392), (86 + k * 18, -360)), cc, 8, b)
            if oc == "tweed":
                for (x_, y_) in ((-120, -220), (130, -230)):
                    shape(ellipse(x_, y_, 26, 34), "#6b4a2f", INK, 5, b)
            for yy in (-300, -230):
                shape(circle(0, yy, 9), INK, None, 0, b)
        elif oc == "hazmat":
            body = smooth([(-170, -480), (170, -480), (bw + 20, -330), (bw + 10, -140, "k"), (-bw - 10, -140, "k"), (-bw - 20, -330)])
            shape(body, "#f2c230", INK, LW, b)
            stroke(line((0, -470), (0, -150)), "#9a7a10", 8, b)
            shape(rrect(-50, -400, 100, 60, 8), WHITE, INK, 6, b)
            shape(poly([(0, -392), (22, -352), (-22, -352)]), "#111111", None, 0, b)
        elif oc == "armor":
            body = smooth([(-160, -470), (160, -470), (bw + 10, -330), (bw, -170, "k"), (-bw, -170, "k"), (-bw - 10, -330)])
            shape(body, "#b8c2cc", INK, LW, b)
            stroke(smooth([(-120, -400), (0, -380), (120, -400)], closed=False), "#8a949e", 10, b)
            stroke(smooth([(-130, -300), (0, -280), (130, -300)], closed=False), "#8a949e", 10, b)
            shape(poly([(-60, -460), (60, -460), (60, -330), (0, -290), (-60, -330)]), col, INK, 8, b)
            stroke(line((0, -450), (0, -310)), c2, 12, b)
            stroke(line((-40, -400), (40, -400)), c2, 12, b)
        else:
            shape(rrect(-bw, -470, bw * 2, 300, 60), col, INK, LW, b)

    def build_arms(self, val, g):
        l, r = parse_arms(val)
        sleeve = {"hazmat": "#f2c230", "armor": "#b8c2cc", "toga": self.skin, "chiton": self.skin}.get(self.outfit, self.col)
        for side, pose in ((-1, l), (1, r)):
            skin = "#f2c230" if self.outfit == "hazmat" else ("#b8c2cc" if self.outfit == "armor" else self.skin)
            draw_arm(g, pose, side, sleeve, skin)

    def _hair_back(self, h):
        hc = self.hair_col
        if self.hair == "long":
            shape(smooth([(-180, -720), (-170, -830), (-90, -890), (0, -900), (90, -890), (170, -830), (180, -720),
                          (200, -560), (150, -470), (-150, -470), (-200, -560)]), hc, INK, self.LW, h)
        elif self.hair == "bun":
            shape(circle(0, -900, 70), hc, INK, self.LW, h)
        elif self.hair == "queue":
            tube([(0, -800), (120, -700), (150, -520)], hc, 30, h, lw=7)

    def _hair_front(self, h):
        hc, LW = self.hair_col, self.LW
        if self.hair in ("short", "long", "bun", "queue"):
            shape(smooth([(-172, -700, "k"), (-160, -800), (-96, -858), (0, -876), (96, -858), (160, -800), (172, -700, "k"),
                          (150, -760), (90, -790), (30, -770), (-40, -796), (-110, -770), (-150, -740)]), hc, INK, LW * 0.9, h)
        elif self.hair == "curly":
            for k in range(9):
                a = math.radians(200 + k * 17.5)
                shape(circle(math.cos(a) * 150, -700 + math.sin(a) * 160, 50), hc, INK, 9, h)
        elif self.hair in ("bald", "side"):
            for sd in (-1, 1):
                shape(smooth([(sd * 172, -650), (sd * 176, -740), (sd * 150, -790), (sd * 130, -720), (sd * 140, -650)]), hc, INK, 9, h)
            stroke(smooth([(-60, -830), (0, -845), (60, -830)], closed=False), WHITE, 10, h, alpha=0.6)

    def _beard(self, h):
        bc, LW = self.beard_col, self.LW
        if self.beard == "full":
            shape(smooth([(-168, -680, "k"), (-160, -600), (-110, -520), (-50, -480), (0, -470), (50, -480), (110, -520),
                          (160, -600), (168, -680, "k"), (120, -640), (60, -600), (0, -596), (-60, -600), (-120, -640)]), bc, INK, LW * 0.8, h)
        elif self.beard == "long":
            shape(smooth([(-150, -660, "k"), (-150, -560), (-100, -440), (-40, -360), (0, -330, "k"), (40, -360), (100, -440),
                          (150, -560), (150, -660, "k"), (90, -620), (0, -600), (-90, -620)]), bc, INK, LW * 0.8, h)
            for k in (-1, 0, 1):
                stroke(smooth([(k * 50, -560), (k * 42, -480), (k * 30, -420)], closed=False), mix(bc, INK, 0.25), 6, h)
        elif self.beard == "goatee":
            shape(smooth([(-40, -560), (40, -560), (24, -490), (0, -470), (-24, -490)]), bc, INK, 8, h)
        elif self.beard == "stubble":
            for (x_, y_) in ((-60, -536), (-30, -522), (0, -518), (30, -522), (60, -536), (-84, -556), (84, -556)):
                shape(circle(x_, y_, 4.5), mix(self.skin, INK, 0.25), None, 0, h)

    def _hat(self, h):
        LW, hc = self.LW, self.hat_col
        t = self.hat
        if t == "laurel":
            for sd in (-1, 1):
                for k in range(7):
                    a = math.radians(180 + 10 + k * 14) if sd < 0 else math.radians(-10 - k * 14)
                    cx, cy = math.cos(a) * 168 * (1 if sd > 0 else 1), -700 + math.sin(a) * 150
                    shape(ellipse(cx, cy, 26, 13, rot=math.degrees(a) + 90 * sd), "#5fae3a", INK, 5, h)
        elif t == "scholar":
            shape(smooth([(-130, -800, "k"), (-120, -900), (120, -900), (130, -800, "k")]), hc or "#1d1d24", INK, LW, h)
            for sd in (-1, 1):
                shape(ellipse(sd * 190, -840, 70, 18, rot=sd * -10), hc or "#1d1d24", INK, 8, h)
        elif t == "emperor":
            shape(rrect(-120, -900, 240, 100, 20), "#f2c230", INK, LW, h)
            shape(rrect(-190, -930, 380, 36, 10), "#1d1d24", INK, 10, h)
            for k in range(-4, 5):
                stroke(line((k * 38, -912), (k * 38, -820)), "#e8302a", 5, h)
                shape(circle(k * 38, -822, 8), "#e8302a", None, 0, h)
        elif t == "turban":
            shape(smooth([(-180, -720), (-176, -850), (-80, -930), (60, -936), (170, -860), (180, -720), (0, -760)]),
                  hc or "#f7f3ea", INK, LW, h)
            for k in range(3):
                stroke(smooth([(-160, -760 - k * 50), (0, -830 - k * 40), (160, -770 - k * 50)], closed=False), INK, 6, h)
            shape(circle(0, -800, 22), "#3a7fd9", INK, 6, h)
        elif t == "tophat":
            shape(ellipse(0, -820, 210, 34), hc or "#1d1d24", INK, LW * 0.8, h)
            shape(smooth([(-130, -830, "k"), (-140, -1080, "k"), (140, -1080, "k"), (130, -830, "k")]), hc or "#1d1d24", INK, LW, h)
            stroke(line((-136, -870), (136, -870)), "#7a1f2b", 26, h)
        elif t == "tudor":
            shape(smooth([(-200, -780), (-120, -880), (60, -900), (200, -820), (190, -770), (0, -790)]), hc or "#1d1d24", INK, LW, h)
            stroke(smooth([(120, -860), (220, -940), (300, -930)], closed=False), WHITE, 22, h)
            stroke(smooth([(120, -860), (220, -940), (300, -930)], closed=False), INK, 4, h)
            for k in range(4):
                shape(circle(-120 + k * 70, -810, 9), "#e8b83a", INK, 3, h)
        elif t == "helmet":
            shape(smooth([(-182, -560), (-182, -800), (-110, -890), (0, -910), (110, -890), (182, -800), (182, -560),
                          (120, -520), (-120, -520)]), "#b8c2cc", INK, LW, h)
            shape(rrect(-140, -730, 280, 46, 14), "#2a2f36", INK, 8, h)
            for k in range(-3, 4):
                shape(circle(k * 30, -600, 6), "#2a2f36", None, 0, h)
            stroke(smooth([(0, -910), (-40, -980), (-110, -1000)], closed=False), "#e8302a", 26, h)
        elif t == "straw":
            shape(ellipse(0, -800, 250, 46), "#f0cf6a", INK, LW * 0.8, h)
            shape(smooth([(-140, -810, "k"), (-120, -930), (120, -930), (140, -810, "k")]), "#f0cf6a", INK, LW, h)
            stroke(line((-136, -836), (136, -836)), "#c43a3a", 18, h)
        elif t == "beret":
            shape(smooth([(-180, -790), (-120, -880), (40, -900), (190, -830), (170, -780), (0, -800)]), hc or "#2c2c34", INK, LW, h)
            stroke(line((20, -900), (30, -930)), hc or "#2c2c34", 12, h)
        elif t == "crown":
            shape(poly([(-140, -820), (-150, -950), (-90, -890), (-40, -970), (0, -900), (40, -970), (90, -890), (150, -950),
                        (140, -820)]), "#f2c230", INK, LW, h)
            for x_ in (-80, 0, 80):
                shape(circle(x_, -850, 14), "#e8302a", INK, 5, h)
        elif t == "chef":
            shape(smooth([(-130, -790), (-180, -900), (-90, -980), (0, -950), (90, -990), (180, -900), (130, -790)]), WHITE, INK, LW, h)
        elif t == "hazmat":
            shape(smooth([(-200, -600), (-200, -820), (-110, -920), (0, -940), (110, -920), (200, -820), (200, -600),
                          (150, -500), (-150, -500)]), "#f2c230", INK, LW, h)
            shape(rrect(-140, -780, 280, 220, 70), "#c9f0ff", INK, 10, h, alpha=0.45)
            stroke(smooth([(-110, -760), (-60, -770)], closed=False), WHITE, 10, h)
        elif t == "hood":
            shape(smooth([(-190, -560), (-196, -790), (-110, -900), (0, -924), (110, -900), (196, -790), (190, -560),
                          (150, -600), (150, -760), (0, -830), (-150, -760), (-150, -600)]), hc or "#6b4a2f", INK, LW, h)
        elif t == "cap":
            shape(smooth([(-170, -770, "k"), (-150, -860), (0, -890), (150, -860), (170, -770, "k")]), hc or "#c43a3a", INK, LW, h)
            shape(ellipse(150, -770, 110, 22), hc or "#c43a3a", INK, 10, h)
