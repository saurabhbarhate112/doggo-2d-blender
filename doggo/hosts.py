"""Host / protagonist candidates for the 'ancient humans' videos (non-dog narrators).

All share the reference look (flat fills, thick near-black outlines, one or two accent colours) and the
same expression vocabulary so any of them can take the narrator role:
    eyes:  dot | wide | shock | happy | closed | laugh | half | side | cry | dead | spiral | stars
    brows: soft | raised | angry | worried | smug | none
    mouth: smile | grin | laugh | open | o | flat | frown | smirk | shout | wobble | teeth
Local design space: origin at the feet (ground contact, x-centred), ~1000 px tall, y down.
"""
import math
import random
from .core import *
from .chars import Character

INK = "#111111"
WHITE = "#ffffff"
MOUTH = "#7a1f2b"
TONGUE = "#f7a1ad"
TEAR = "#62c4ff"
BLUSH = "#ff8f8f"


# ------------------------------------------------------------------ small helpers
def tube(pts, color, w, parent, lw=18, ink=INK):
    """outlined tube (limb / sleeve): ink stroke then colour stroke on top"""
    stroke(smooth(pts, closed=False), ink, w + 2 * lw, parent)
    stroke(smooth(pts, closed=False), color, w, parent)


def blob(cx, cy, r, seed=1, n=7, jit=0.22):
    rnd = random.Random(seed)
    return smooth([(cx + math.cos(2 * math.pi * i / n) * r * (1 + rnd.uniform(-jit, jit)),
                    cy + math.sin(2 * math.pi * i / n) * r * (1 + rnd.uniform(-jit, jit))) for i in range(n)])


def bone(parent, a, b, r=18, w=24, color="#fbf6e8", lw=8, ink=INK):
    """cartoon bone between points a and b (outlines first, fills on top -> clean union)"""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    knobs = []
    for (cx, cy), sgn in ((a, -1), (b, 1)):
        for k in (-1, 1):
            knobs.append((cx + px * r * 0.72 * k + ux * r * 0.25 * sgn, cy + py * r * 0.72 * k + uy * r * 0.25 * sgn))
    for k in knobs:
        shape(circle(*k, r + lw), ink, None, 0, parent)
    stroke(line(a, b), ink, w + 2 * lw, parent)
    for k in knobs:
        shape(circle(*k, r), color, None, 0, parent)
    stroke(line(a, b), color, w, parent)


def bell(parent, x, y, r=24, color="#ffd23a"):
    shape(circle(x, y, r), color, INK, 7, parent)
    stroke(line((x - r * 0.55, y + r * 0.25), (x + r * 0.55, y + r * 0.25)), INK, 5, parent)
    shape(circle(x, y + r * 0.55, r * 0.16), INK, None, 0, parent)
    shape(circle(x - r * 0.35, y - r * 0.35, r * 0.2), WHITE, None, 0, parent)


def leopard_spots(parent, spots, color="#6e3d1c"):
    for i, (x, y, r) in enumerate(spots):
        shape(blob(x, y, r, seed=i + 3, n=6, jit=0.3), color, None, 0, parent)


# ------------------------------------------------------------------ shared expression kit
def face_part(slot, val, g, fk):
    """fk: L, R (eye centres), er (eye radius), by (brow height above eye), bw (brow half width),
    M (mouth centre), mw (mouth half width), lw (detail line width), eye_col (dot colour)"""
    ink = fk.get("ink", INK)
    lw = fk["lw"]
    er = fk["er"]
    ec = fk.get("eye_col", ink)
    if slot == "eyes":
        for i, (cx, cy) in enumerate((fk["L"], fk["R"])):
            side = -1 if i == 0 else 1
            if val in ("dot", "angry"):
                shape(ellipse(cx, cy, er * 0.82, er), ec, None, 0, g)
                if ec == ink:
                    shape(circle(cx + er * 0.3, cy - er * 0.4, er * 0.27), WHITE, None, 0, g)
            elif val == "wide":
                shape(ellipse(cx, cy, er * 1.85, er * 2.05), WHITE, ink, lw, g)
                shape(circle(cx, cy + er * 0.25, er * 0.9), ink, None, 0, g)
                shape(circle(cx + er * 0.3, cy - er * 0.1, er * 0.27), WHITE, None, 0, g)
            elif val == "shock":
                shape(ellipse(cx, cy - er * 0.4, er * 1.95, er * 2.3), WHITE, ink, lw, g)
                shape(circle(cx, cy - er * 0.3, er * 0.36), ink, None, 0, g)
            elif val == "happy":
                stroke(smooth([(cx - er * 1.25, cy + er * 0.5), (cx, cy - er * 0.75), (cx + er * 1.25, cy + er * 0.5)],
                              closed=False), ec, lw * 1.2, g)
            elif val == "closed":
                stroke(smooth([(cx - er * 1.2, cy - er * 0.25), (cx, cy + er * 0.6), (cx + er * 1.2, cy - er * 0.25)],
                              closed=False), ec, lw * 1.15, g)
            elif val == "laugh":
                s = -side
                stroke(poly([(cx - s * er * 1.0, cy - er * 0.95), (cx + s * er * 1.0, cy), (cx - s * er * 1.0, cy + er * 0.95)],
                            closed=False), ec, lw * 1.2, g)
            elif val == "half":
                r = er * 0.95
                shape(path(f"M{cx - r},{cy} A{r},{r} 0 0 0 {cx + r},{cy} Z"), ec, None, 0, g)
                stroke(line((cx - er * 1.35, cy - er * 0.05), (cx + er * 1.35, cy - er * 0.05)), ink, lw, g)
            elif val == "side":
                shape(ellipse(cx - er * 0.55, cy, er * 0.82, er), ec, None, 0, g)
            elif val == "cry":
                stroke(smooth([(cx - er * 1.3, cy + er * 0.2), (cx, cy - er * 0.6), (cx + er * 1.3, cy + er * 0.2)],
                              closed=False), ec, lw * 1.2, g)
                x0 = cx + side * er * 0.9
                stroke(smooth([(x0, cy + er * 0.4), (x0 + side * er * 0.5, cy + er * 2.5), (x0 + side * er * 0.2, cy + er * 4.6)],
                              closed=False), TEAR, er * 0.9, g, taper=(0.7, 1.25))
            elif val == "dead":
                for a, b in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
                    stroke(line((cx + a[0] * er, cy + a[1] * er), (cx + b[0] * er, cy + b[1] * er)), ec, lw, g)
            elif val == "spiral":
                pts = [(cx + math.cos(k / 3.2) * k * er / 13, cy + math.sin(k / 3.2) * k * er / 13) for k in range(0, 26)]
                stroke(smooth(pts, closed=False), ec, lw * 0.7, g)
            elif val == "stars":
                r1, r2 = er * 1.6, er * 0.7
                pts = [(cx + math.cos(math.radians(-90 + 36 * k)) * (r1 if k % 2 == 0 else r2),
                        cy + math.sin(math.radians(-90 + 36 * k)) * (r1 if k % 2 == 0 else r2), "k") for k in range(10)]
                shape(smooth(pts), "#ffd83a", ink, lw * 0.8, g)
    elif slot == "brows":
        by, bw = fk["by"], fk["bw"]
        bl = fk.get("brow_w", lw)
        bc = fk.get("brow_col", ink)
        for i, (cx, cy) in enumerate((fk["L"], fk["R"])):
            side = -1 if i == 0 else 1
            y = cy - by
            o, n = cx + side * bw, cx - side * bw          # outer / inner end
            if val == "soft":
                stroke(smooth([(o, y + bw * 0.25), (cx, y - bw * 0.2), (n, y + bw * 0.15)], closed=False), bc, bl, g)
            elif val == "raised":
                stroke(smooth([(o, y - bw * 0.1), (cx, y - bw * 0.65), (n, y - bw * 0.25)], closed=False), bc, bl, g)
            elif val == "angry":
                stroke(line((o, y - bw * 0.3), (n, y + bw * 0.45)), bc, bl * 1.15, g)
            elif val == "worried":
                stroke(line((o, y + bw * 0.35), (n, y - bw * 0.35)), bc, bl, g)
            elif val == "smug":
                if side < 0:
                    stroke(line((o, y + bw * 0.05), (n, y + bw * 0.35)), bc, bl, g)
                else:
                    stroke(smooth([(n, y - bw * 0.15), (cx, y - bw * 0.6), (o, y - bw * 0.35)], closed=False), bc, bl, g)
    elif slot == "mouth":
        mx, my = fk["M"]
        w = fk["mw"]
        mc = fk.get("mouth_col", MOUTH)
        if val == "smile":
            stroke(smooth([(mx - w, my - w * 0.15), (mx, my + w * 0.38), (mx + w, my - w * 0.15)], closed=False), ink, lw, g)
        elif val in ("grin", "laugh"):
            k = 1.0 if val == "grin" else 1.18
            d = smooth([(mx - w * k, my - w * 0.12, "k"), (mx + w * k, my - w * 0.12, "k"), (mx + w * 0.72 * k, my + w * 0.6 * k),
                        (mx, my + w * 0.85 * k), (mx - w * 0.72 * k, my + w * 0.6 * k)])
            shape(d, mc, None, 0, g)
            shape(ellipse(mx + w * 0.12, my + w * 0.6 * k, w * 0.42 * k, w * 0.22 * k), TONGUE, None, 0, g)
            if fk.get("teeth", True):
                shape(rrect(mx - w * 0.82 * k, my - w * 0.12, w * 1.64 * k, w * 0.26, w * 0.08), WHITE, None, 0, g)
                gap = fk.get("gap_tooth")
                if gap is not None:
                    shape(rect(mx + gap * w - w * 0.1, my - w * 0.12, w * 0.2, w * 0.26), mc, None, 0, g)
            shape(d, None, ink, lw, g)
        elif val == "open":
            d = smooth([(mx - w * 0.7, my), (mx, my - w * 0.12), (mx + w * 0.7, my), (mx + w * 0.5, my + w * 0.6),
                        (mx, my + w * 0.75), (mx - w * 0.5, my + w * 0.6)])
            shape(d, mc, None, 0, g)
            shape(ellipse(mx, my + w * 0.55, w * 0.32, w * 0.16), TONGUE, None, 0, g)
            shape(d, None, ink, lw, g)
        elif val == "o":
            shape(ellipse(mx, my + w * 0.2, w * 0.3, w * 0.4), mc, ink, lw, g)
        elif val == "flat":
            stroke(line((mx - w * 0.6, my + w * 0.1), (mx + w * 0.6, my + w * 0.1)), ink, lw, g)
        elif val == "frown":
            stroke(smooth([(mx - w * 0.75, my + w * 0.4), (mx, my), (mx + w * 0.75, my + w * 0.4)], closed=False), ink, lw, g)
        elif val == "smirk":
            stroke(smooth([(mx - w * 0.75, my + w * 0.18), (mx + w * 0.1, my + w * 0.22), (mx + w * 0.8, my - w * 0.18)],
                          closed=False), ink, lw, g)
            stroke(smooth([(mx + w * 0.7, my - w * 0.32), (mx + w * 0.86, my - w * 0.16), (mx + w * 0.8, my + w * 0.02)],
                          closed=False), ink, lw * 0.7, g)
        elif val == "shout":
            d = smooth([(mx - w * 1.05, my - w * 0.2), (mx + w * 1.05, my - w * 0.2), (mx + w * 0.8, my + w * 0.95),
                        (mx, my + w * 1.15), (mx - w * 0.8, my + w * 0.95)])
            shape(d, mc, None, 0, g)
            shape(ellipse(mx, my + w * 0.85, w * 0.5, w * 0.24), TONGUE, None, 0, g)
            shape(d, None, ink, lw, g)
        elif val == "wobble":
            pts = [(mx - w * 0.8 + w * 0.32 * k, my + w * 0.2 + (w * 0.12 if k % 2 else -w * 0.12)) for k in range(6)]
            stroke(smooth(pts, closed=False), ink, lw, g)
        elif val == "teeth":
            shape(rrect(mx - w * 0.8, my - w * 0.1, w * 1.6, w * 0.55, w * 0.18), WHITE, ink, lw * 0.9, g)
            stroke(line((mx - w * 0.8, my + w * 0.17), (mx + w * 0.8, my + w * 0.17)), ink, lw * 0.6, g)
            for k in (-0.4, 0, 0.4):
                stroke(line((mx + w * k, my - w * 0.1), (mx + w * k, my + w * 0.45)), ink, lw * 0.6, g)


class Host(Character):
    FK = {}

    def build_option(self, slot, val, g):
        if slot in ("eyes", "brows", "mouth"):
            face_part(slot, val, g, self.FK)
        elif slot == "arms":
            self.build_arms(val, g)

    def build_arms(self, val, g):
        pass

    def _root(self, parent, x, y, s, flip, name):
        self.slot_parent = {}
        self.root = group(parent, x, y, s=(-s if flip else s, s), name=name)
        return self.root


# ================================================================== A  GRUG (caveman)
SKIN = "#f6c9a0"
SKIN_D = "#e5a67c"
HAIR = "#3b2416"
FUR = "#f2a33a"
SPOT = "#71401e"
WOOD = "#a96b39"
WOOD_D = "#7a4721"
BONE_C = "#fbf6e8"


class Caveman(Host):
    """Grug: chibi caveman with spiky mane, unibrow, gap-tooth grin, one-shoulder leopard tunic."""
    FK = dict(L=(-72, -680), R=(72, -680), er=17, by=50, bw=34, M=(0, -566), mw=64, lw=11, gap_tooth=0.3)
    LW = 20

    def __init__(self, parent=None, x=960, y=1000, s=0.6, flip=False, eyes="dot", brows="soft", mouth="grin",
                 arms="club", club=True):
        o = self._root(parent, x, y, s, flip, "grug")
        LW = self.LW
        self.body = group(o, name="body")
        b = self.body
        # legs + feet
        for sd in (-1, 1):
            tube([(sd * 72, -200), (sd * 78, -120), (sd * 84, -50)], SKIN, 54, b, lw=LW * 0.85)
        for sd in (-1, 1):
            foot = smooth([(sd * 58, -62), (sd * 44, -20), (sd * 62, 2), (sd * 150, 4), (sd * 190, -14), (sd * 176, -48),
                           (sd * 120, -66)])
            shape(foot, SKIN, INK, LW * 0.8, b)
            for k in range(3):
                tx = sd * (150 + k * 14)
                stroke(smooth([(tx, -4), (tx + sd * 4, -20)], closed=False), INK, 6, b)
            for k, yy in enumerate((-150, -115)):
                stroke(line((sd * (98 + 2 * k), yy), (sd * (112 + 2 * k), yy - 10)), INK, 5, b)
        # torso
        shape(smooth([(-150, -458), (150, -458), (174, -300), (164, -205), (-164, -205), (-174, -300)]), SKIN, INK, LW, b)
        # one-shoulder leopard tunic with zig-zag hem
        hem = []
        xs = [178 - k * 44.5 for k in range(9)]
        for k, xx in enumerate(xs):
            hem.append((xx, -198 if k % 2 == 0 else -148, "k"))
        tun = [(-170, -350, "k"), (36, -472, "k"), (112, -480), (160, -452, "k"), (174, -330)] + hem + [(-176, -262)]
        shape(smooth(tun), FUR, None, 0, b)
        leopard_spots(b, [(-95, -300, 19), (-20, -250, 15), (62, -335, 21), (112, -232, 17), (-132, -222, 13),
                          (22, -405, 14), (124, -392, 13), (-42, -345, 12), (58, -200, 12), (-70, -190, 10),
                          (140, -300, 10)], SPOT)
        shape(smooth(tun), None, INK, LW, b)
        # rope belt + knot
        tube([(-176, -262), (0, -250), (176, -258)], "#9b6633", 16, b, lw=6)
        shape(circle(56, -252, 17), "#9b6633", INK, 6, b)
        tube([(52, -240), (44, -200)], "#9b6633", 10, b, lw=5)
        tube([(64, -240), (76, -205)], "#9b6633", 10, b, lw=5)
        # ---- head
        self.head = group(o, 0, -480, name="head")
        h = group(self.head, 0, 480)
        cx, cy = 0, -712
        pts = []
        N = 16
        for k in range(N + 1):
            th = math.radians(-28 + (236 * k / N))
            r = 300 if k % 2 == 0 else 238
            pts.append((cx + math.cos(th) * r, cy - math.sin(th) * r, "k" if k % 2 == 0 else None))
        pts = [(p[0], p[1], "k") if p[2] else (p[0], p[1]) for p in pts]
        pts += [(-200, -540), (200, -540)]
        shape(smooth(pts), HAIR, INK, LW, h)                                  # back mane
        for sd in (-1, 1):
            shape(ellipse(sd * 198, -688, 30, 44), SKIN, INK, LW * 0.8, h)
        head = smooth([(-196, -700), (-186, -800), (-120, -858), (0, -872), (120, -858), (186, -800), (196, -700),
                       (183, -592), (122, -508), (0, -482), (-122, -508), (-183, -592)])
        shape(head, SKIN, INK, LW, h)
        for sx_ in (-1, 1):
            shape(ellipse(sx_ * 128, -606, 30, 17), BLUSH, None, 0, h, alpha=0.45)
        for (sx_, sy_) in ((-62, -518), (-32, -506), (0, -501), (32, -506), (62, -518), (-86, -536), (86, -536),
                           (-48, -526), (48, -526), (-16, -514), (16, -514)):
            shape(circle(sx_, sy_, 4.5), SKIN_D, None, 0, h)
        fr = [(-197, -748, "k"), (-188, -808), (-122, -870), (0, -888), (122, -870), (188, -808), (197, -748, "k")]
        tips = [(158, -770), (118, -812), (78, -768), (34, -814), (-12, -772), (-56, -814), (-98, -770), (-140, -812),
                (-172, -768)]
        fr += [(x_, y_, "k") for x_, y_ in tips]
        shape(smooth(fr), HAIR, INK, LW * 0.9, h)
        stroke(smooth([(-120, -850), (-60, -868), (10, -870)], closed=False), "#5d3a22", 9, h)
        bone(h, (60, -905), (175, -860), r=17, w=22, lw=8)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})
        shape(ellipse(0, -630, 46, 35), "#f0b388", INK, 11, self.face)
        for sd in (-1, 1):
            shape(ellipse(sd * 15, -620, 6, 5), INK, None, 0, self.face)
        self.club = club
        self._init_slots({"arms": (o, arms)})

    def build_option(self, slot, val, g):
        if slot == "brows":                    # one glorious unibrow
            P = {"soft": [(-132, -722), (-74, -744), (0, -730), (74, -744), (132, -722)],
                 "angry": [(-132, -748), (-64, -736), (0, -708, "k"), (64, -736), (132, -748)],
                 "worried": [(-132, -712), (-64, -738), (0, -752, "k"), (64, -738), (132, -712)],
                 "raised": [(-126, -758), (-66, -786), (0, -772), (66, -786), (126, -758)],
                 "smug": [(-132, -722), (-62, -726), (0, -734), (70, -768), (132, -760)]}.get(val)
            if P:
                stroke(smooth(P, closed=False), HAIR, 26, g, taper=None)
            return
        super().build_option(slot, val, g)

    def build_arms(self, val, g):
        LW = self.LW
        if val == "club":
            A, B = (186, -392), (340, -800)
            dx, dy = B[0] - A[0], B[1] - A[1]
            L = math.hypot(dx, dy)
            ux, uy = dx / L, dy / L
            px, py = -uy, ux
            M1 = (A[0] + dx * 0.55, A[1] + dy * 0.55)
            cl = [(A[0] - px * 17, A[1] - py * 17), (M1[0] - px * 32, M1[1] - py * 32), (B[0] - px * 64, B[1] - py * 64),
                  (B[0] + ux * 58, B[1] + uy * 58), (B[0] + px * 64, B[1] + py * 64), (M1[0] + px * 32, M1[1] + py * 32),
                  (A[0] + px * 17, A[1] + py * 17), (A[0] - ux * 8, A[1] - uy * 8)]
            shape(smooth(cl), WOOD, INK, LW * 0.9, g)
            shape(ellipse(B[0] - 12, B[1] + 10, 13, 9, rot=20), WOOD_D, None, 0, g)
            shape(ellipse(B[0] + 26, B[1] - 28, 9, 7), WOOD_D, None, 0, g)
            stroke(smooth([(M1[0] + 6, M1[1] - 40), (M1[0] + 16, M1[1] - 90), (B[0] + 4, B[1] + 70)], closed=False),
                   WOOD_D, 7, g)
            tube([(150, -436), (246, -372), (220, -472)], SKIN, 46, g, lw=LW * 0.85)
            shape(circle(222, -480, 36), SKIN, INK, LW * 0.85, g)
            stroke(smooth([(196, -500), (222, -462), (248, -500)], closed=False), INK, 6, g)
            tube([(-150, -436), (-250, -340), (-176, -262)], SKIN, 46, g, lw=LW * 0.85)
            shape(circle(-176, -262, 34), SKIN, INK, LW * 0.85, g)
        else:
            from .people import draw_arm, parse_arms
            l, r = parse_arms(val)
            for side, pose in ((-1, l), (1, r)):
                draw_arm(g, pose, side, SKIN, SKIN, w=46, lw=LW * 0.85, hand_r=34)


# ================================================================== B  JINX (court jester, original design)
PURP = "#7a3fd2"
PURP_D = "#5b2aa6"
GOLD = "#ffc52e"
JSKIN = "#ffdcc0"


class Jester(Host):
    """Jinx: harlequin court jester, three-flop belled hat, ruff, curly shoes; carries a marotte (mini-me puppet)."""
    FK = dict(L=(-56, -702), R=(56, -702), er=15, by=46, bw=28, M=(0, -626), mw=58, lw=10)
    LW = 18

    def __init__(self, parent=None, x=960, y=1000, s=0.6, flip=False, eyes="dot", brows="soft", mouth="grin",
                 arms="marotte"):
        o = self._root(parent, x, y, s, flip, "jinx")
        LW = self.LW
        self.body = b = group(o, name="body")
        # legs (two-tone hose) + curly shoes
        tube([(-52, -262), (-58, -140), (-64, -52)], PURP, 38, b, lw=LW * 0.8)
        tube([(52, -262), (58, -140), (64, -52)], GOLD, 38, b, lw=LW * 0.8)
        for sd, col in ((-1, GOLD), (1, PURP)):
            shoe = smooth([(sd * 40, -66), (sd * 36, -12), (sd * 80, 2), (sd * 160, -2), (sd * 214, -42, "k"),
                           (sd * 150, -40), (sd * 92, -62)])
            shape(shoe, col, INK, LW * 0.8, b)
            stroke(smooth([(sd * 214, -42), (sd * 232, -78), (sd * 208, -96), (sd * 192, -78)], closed=False), INK, LW * 0.8, b)
            stroke(smooth([(sd * 214, -42), (sd * 232, -78), (sd * 208, -96), (sd * 192, -78)], closed=False), col, LW * 0.8 - 8, b)
            bell(b, sd * 192, -66, 17)
        # tunic: purple left half, gold right half, harlequin diamonds, pointed hem with bells
        top = [(-122, -548), (0, -556)]
        hem_x = [168, 126, 84, 42, 0, -42, -84, -126, -168]
        hem = [(x_, -250 if k % 2 == 0 else -196, "k") for k, x_ in enumerate(hem_x)]
        full = [(-122, -548), (122, -548), (162, -420), (168, -250, "k")] + hem[1:-1] + [(-168, -250, "k"), (-162, -420)]
        left = [(-122, -548), (0, -556, "k"), (0, -250, "k"), (-42, -196, "k"), (-84, -250, "k"), (-126, -196, "k"),
                (-168, -250, "k"), (-162, -420)]
        right = [(0, -556, "k"), (122, -548), (162, -420), (168, -250, "k"), (126, -196, "k"), (84, -250, "k"),
                 (42, -196, "k"), (0, -250, "k")]
        shape(smooth(left), PURP, None, 0, b)
        shape(smooth(right), GOLD, None, 0, b)
        for (dx_, dy_) in ((70, -470), (105, -360), (52, -320)):
            for sd, col in ((-1, GOLD), (1, PURP)):
                x_, y_ = sd * dx_, dy_
                shape(poly([(x_, y_ - 36), (x_ + 24, y_), (x_, y_ + 36), (x_ - 24, y_)]), col, None, 0, b)
        stroke(line((0, -552), (0, -250)), INK, 7, b)
        shape(smooth(full), None, INK, LW, b)
        for k, x_ in enumerate(hem_x):
            if k % 2 == 1:
                bell(b, x_, -184, 15)
        for yy in (-470, -400, -330):
            shape(circle(0, yy, 13), WHITE, INK, 6, b)
        self.arms_slot_parent = o
        self._init_slots({"arms": (o, arms)})
        # ruff collar
        rp = []
        for k in range(28):
            a_ = 2 * math.pi * k / 28
            rr = 1.0 if k % 2 == 0 else 0.8
            rp.append((math.cos(a_) * 148 * rr, -548 + math.sin(a_) * 46 * rr, "k"))
        shape(smooth(rp), WHITE, INK, 8, o)
        # head
        self.head = group(o, 0, -560, name="head")
        h = group(self.head, 0, 560)
        self._hat_back(h)
        for sd in (-1, 1):
            shape(ellipse(sd * 146, -690, 24, 34), JSKIN, INK, LW * 0.8, h)
        shape(ellipse(0, -694, 148, 150), JSKIN, INK, LW, h)
        for sd in (-1, 1):
            shape(ellipse(sd * 98, -646, 26, 15), BLUSH, None, 0, h, alpha=0.5)
        shape(poly([(76, -666), (88, -646), (76, -626), (64, -646)]), "#ff3b55", None, 0, h)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})
        shape(ellipse(0, -664, 17, 14), "#ffb196", INK, 8, self.face)
        self._hat_front(h)

    def _hat_back(self, h):
        LW = self.LW
        flops = [
            (GOLD, [(-140, -770), (-215, -858), (-352, -842, "k"), (-238, -958), (-40, -850)], (-352, -830)),
            (PURP, [(-46, -840), (-62, -968), (12, -1078, "k"), (58, -960), (46, -840)], (12, -1064)),
            (GOLD, [(140, -770), (215, -858), (352, -842, "k"), (238, -958), (40, -850)], (352, -830)),
        ]
        for col, pts, tip in flops:
            shape(smooth(pts), col, INK, LW, h)
        self._bells = [tip for _, _, tip in flops]

    def _hat_front(self, h):
        LW = self.LW
        cap = smooth([(-152, -722, "k"), (-142, -800), (-82, -852), (0, -866), (82, -852), (142, -800), (152, -722, "k"),
                      (0, -752)])
        shape(cap, PURP_D, INK, LW, h)
        tube([(-150, -728), (0, -758), (150, -728)], GOLD, 26, h, lw=7)
        for k in range(-2, 3):
            x_ = k * 55
            y_ = -744 - (12 if k == 0 else (8 if abs(k) == 1 else 0))
            shape(poly([(x_, y_ - 10), (x_ + 8, y_), (x_, y_ + 10), (x_ - 8, y_)]), "#ff3b55", None, 0, h)
        for (bx, by_) in self._bells:
            bell(h, bx, by_ + 18, 24)

    def build_arms(self, val, g):
        LW = self.LW
        if val == "marotte":
            # marotte (stick with a mini-me head) held up and out in the left hand
            A, B = (-322, -470), (-468, -858)
            stroke(line(A, B), INK, 22 + 14, g)
            stroke(line(A, B), "#9a6232", 22, g)
            mh = group(g, -482, -910, s=0.36, rot=-8)
            for col, pts in ((GOLD, [(-140, -76), (-215, -164), (-352, -148, "k"), (-238, -264), (-40, -156)]),
                             (PURP, [(140, -76), (215, -164), (352, -148, "k"), (238, -264), (40, -156)])):
                shape(smooth(pts), col, INK, 22, mh)
            shape(circle(0, 0, 150), JSKIN, INK, 24, mh)
            for sd in (-1, 1):
                bell(mh, sd * 352, -110, 34)
                shape(ellipse(sd * 52, -14, 16, 20), INK, None, 0, mh)
            shape(smooth([(-78, 34, "k"), (78, 34, "k"), (52, 84), (0, 100), (-52, 84)]), MOUTH, INK, 14, mh)
            shape(circle(0, 8, 17), "#ff3b55", INK, 9, mh)
            for sd in (-1, 1):
                shape(ellipse(sd * 98, 40, 24, 14), BLUSH, None, 0, mh, alpha=0.5)
            tube([(-112, -520), (-246, -488), (-344, -596)], PURP, 42, g, lw=LW * 0.8)
            shape(circle(-346, -604, 30), JSKIN, INK, LW * 0.8, g)
            tube([(112, -520), (212, -440), (148, -352)], GOLD, 42, g, lw=LW * 0.8)
            shape(circle(146, -350, 29), JSKIN, INK, LW * 0.8, g)
        elif val == "rest":
            tube([(-112, -520), (-175, -420), (-180, -320)], PURP, 42, g, lw=LW * 0.8)
            shape(circle(-180, -318, 29), JSKIN, INK, LW * 0.8, g)
            tube([(112, -520), (175, -420), (180, -320)], GOLD, 42, g, lw=LW * 0.8)
            shape(circle(180, -318, 29), JSKIN, INK, LW * 0.8, g)


# ================================================================== C  STIX (time-travelling explorer stickman)
KHAKI = "#ead29a"
KHAKI_D = "#c9a865"
SCARF = "#e8302a"
LEATHER = "#8c5a2e"


class Explorer(Host):
    """Stix: big-headed stickman explorer: pith helmet, red scarf, satchel, magnifying glass."""
    FK = dict(L=(-60, -778), R=(60, -778), er=15, by=48, bw=30, M=(0, -700), mw=56, lw=10)
    LW = 20

    def __init__(self, parent=None, x=960, y=1000, s=0.6, flip=False, eyes="dot", brows="soft", mouth="smile",
                 arms="magnify"):
        o = self._root(parent, x, y, s, flip, "stix")
        LW = self.LW
        self.body = b = group(o, name="body")
        stroke(smooth([(0, -300), (-38, -150), (-70, -6)], closed=False), INK, LW, b)
        stroke(smooth([(0, -300), (42, -150), (76, -6)], closed=False), INK, LW, b)
        for sd in (-1, 1):
            shoe = smooth([(sd * 52, -26), (sd * 60, -2), (sd * 128, 4), (sd * 134, -16), (sd * 100, -34)])
            shape(shoe, LEATHER, INK, 10, b)
        stroke(line((0, -628), (0, -296)), INK, LW, b)
        # satchel + strap
        stroke(line((46, -600), (-92, -372)), LEATHER, 16, b)
        stroke(line((46, -600), (-92, -372)), "#6b4220", 4, b)
        shape(rrect(-176, -410, 124, 92, 14), LEATHER, INK, 10, b)
        shape(smooth([(-176, -404, "k"), (-52, -404, "k"), (-60, -352), (-114, -338), (-168, -352)]), "#6b4220", INK, 9, b)
        shape(rrect(-124, -364, 20, 18, 4), GOLD, INK, 5, b)
        self._init_slots({"arms": (o, arms)})
        # head
        self.head = group(o, 0, -620, name="head")
        h = group(self.head, 0, 620)
        shape(circle(0, -786, 166), WHITE, INK, LW, h)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})
        # pith helmet
        shape(ellipse(0, -846, 238, 34), KHAKI, INK, LW * 0.8, h)
        dome = smooth([(-176, -852, "k"), (-160, -940), (-92, -1002), (0, -1018), (92, -1002), (160, -940), (176, -852, "k")])
        shape(dome, KHAKI, INK, LW, h)
        stroke(smooth([(-120, -970), (-50, -1000), (20, -1004)], closed=False), "#f6e6bd", 12, h)
        tube([(-172, -872), (0, -880), (172, -872)], "#a6442c", 22, h, lw=7)
        stroke(line((0, -1018), (0, -1034)), INK, 14, h)
        # red scarf with flapping tails
        tail = smooth([(36, -630), (120, -646), (176, -620), (228, -640, "k"), (212, -604, "k"), (236, -584, "k"),
                       (168, -582), (110, -606), (40, -604)])
        shape(tail, SCARF, INK, 10, h)
        shape(rrect(-78, -652, 156, 44, 20), SCARF, INK, 10, h)
        stroke(smooth([(-50, -640), (0, -632), (50, -640)], closed=False), "#b51f1a", 6, h)

    def build_arms(self, val, g):
        LW = self.LW
        if val == "magnify":
            stroke(smooth([(0, -560), (-110, -470), (-30, -392)], closed=False), INK, LW, g)
            stroke(smooth([(0, -560), (128, -520), (176, -626)], closed=False), INK, LW, g)
            self._magnifier = True
        elif val == "rest":
            stroke(smooth([(0, -560), (-80, -450), (-110, -340)], closed=False), INK, LW, g)
            stroke(smooth([(0, -560), (80, -450), (110, -340)], closed=False), INK, LW, g)
        elif val == "point":
            stroke(smooth([(0, -560), (-80, -450), (-110, -340)], closed=False), INK, LW, g)
            stroke(smooth([(0, -560), (140, -580), (250, -600)], closed=False), INK, LW, g)

    def add_magnifier(self, eye_val="dot"):
        """magnifying glass in front of the right eye (call after construction, hero pose)"""
        g = group(self.head, 0, 620)
        stroke(line((178, -630), (128, -716)), INK, 34, g)
        stroke(line((178, -630), (128, -716)), LEATHER, 20, g)
        shape(circle(76, -786, 88), "#dff4ff", None, 0, g, alpha=0.55)
        shape(ellipse(70, -782, 46, 52), WHITE, INK, 9, g)
        shape(circle(66, -770, 25), INK, None, 0, g)
        shape(circle(76, -782, 8), WHITE, None, 0, g)
        shape(circle(76, -786, 88), None, INK, 18, g)
        stroke(smooth([(20, -840), (40, -858), (66, -864)], closed=False), WHITE, 9, g)
        return g


# ================================================================== D  ROCKY (a rock who has seen everything)
STONE = "#a5a9b5"
STONE_L = "#bfc3cd"
STONE_D = "#878b98"
MOSS = "#7cc24c"
MOSS_D = "#4f9a2f"


class Rock(Host):
    """Rocky: a mossy boulder with stick limbs and heavy stone brows."""
    FK = dict(L=(-98, -478), R=(98, -478), er=24, by=66, bw=46, M=(0, -352), mw=74, lw=12,
              brow_w=26, brow_col="#454852")
    LW = 22

    def __init__(self, parent=None, x=960, y=1000, s=0.6, flip=False, eyes="wide", brows="soft", mouth="smile",
                 arms="axe"):
        o = self._root(parent, x, y, s, flip, "rocky")
        LW = self.LW
        self.body = b = group(o, name="body")
        for sd in (-1, 1):
            stroke(smooth([(sd * 108, -190), (sd * 114, -90), (sd * 122, -4)], closed=False), INK, LW, b)
            stroke(line((sd * 122, -4), (sd * 170, 0)), INK, LW, b)
        self._init_slots({"arms": (o, arms)})
        body = smooth([(-302, -262), (-322, -422), (-272, -572), (-152, -662), (0, -692), (152, -672), (266, -592),
                       (322, -452), (306, -282), (232, -186), (0, -160), (-212, -180)])
        shape(body, STONE, None, 0, o)
        shape(smooth([(-262, -432), (-232, -560), (-132, -630), (0, -650), (82, -642), (-40, -604), (-168, -532),
                      (-236, -424)]), STONE_L, None, 0, o)
        shape(smooth([(304, -420), (288, -292), (222, -206), (62, -180), (202, -236), (262, -330)]), STONE_D, None, 0, o)
        for (x_, y_, r_) in ((-206, -352, 7), (-152, -246, 6), (222, -402, 8), (252, -476, 5), (-106, -604, 6),
                             (122, -258, 7), (-262, -482, 5), (196, -560, 6), (-60, -220, 5), (150, -620, 4)):
            shape(circle(x_, y_, r_), "#7b7f8b", None, 0, o)
        stroke(smooth([(182, -642), (160, -592), (186, -562), (170, -520)], closed=False), "#5f6370", 7, o)
        stroke(smooth([(-272, -302), (-232, -282), (-218, -240)], closed=False), "#5f6370", 7, o)
        shape(body, None, INK, LW, o)
        # moss cap + flower
        moss = smooth([(-172, -652), (-122, -702), (-40, -722), (62, -716), (142, -690), (174, -656), (112, -642),
                       (40, -662), (-40, -656), (-112, -638)])
        shape(moss, MOSS, INK, 11, o)
        for (x0, y0, x1, y1) in ((-92, -706, -98, -738), (-30, -718, -24, -752), (110, -698, 120, -726), (-140, -680, -156, -704)):
            stroke(line((x0, y0), (x1, y1)), MOSS_D, 8, o)
        stroke(smooth([(48, -714), (58, -760), (76, -800)], closed=False), MOSS_D, 8, o)
        for k in range(5):
            a_ = math.radians(-90 + 72 * k)
            shape(circle(76 + math.cos(a_) * 17, -806 + math.sin(a_) * 17, 14), WHITE, INK, 5, o)
        shape(circle(76, -806, 10), "#ffcf3a", None, 0, o)
        self.face = group(o, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})

    def build_arms(self, val, g):
        LW = self.LW
        if val == "axe":
            stroke(smooth([(-302, -372), (-372, -300), (-372, -212)], closed=False), INK, LW, g)
            stroke(smooth([(300, -392), (392, -462), (420, -580)], closed=False), INK, LW, g)
            ax = group(g, 436, -652, rot=-16)
            edge = [(0, -96), (16, -84), (24, -66), (38, -52), (40, -30), (52, -12), (48, 12), (54, 30), (42, 50),
                    (30, 68), (8, 76), (-12, 72), (-30, 66), (-42, 46), (-52, 30), (-48, 6), (-52, -14), (-40, -34),
                    (-36, -56), (-22, -70), (-12, -86)]
            shape(poly(edge), "#a1937b", None, 0, ax)
            for pts, col in (([(0, -90), (22, -60), (4, -26), (-16, -56)], "#c4b89f"),
                             ([(30, -40), (48, 8), (20, 22), (10, -14)], "#7f735f"),
                             ([(-44, -14), (-18, 4), (-26, 52), (-48, 30)], "#c4b89f"),
                             ([(-2, 4), (24, 34), (6, 70), (-16, 36)], "#8e8270")):
                shape(poly(pts), col, None, 0, ax)
            shape(poly(edge), None, INK, 9, ax)
            stroke(smooth([(400, -598), (418, -584), (440, -590)], closed=False), INK, LW * 0.8, g)
        elif val == "rest":
            stroke(smooth([(-302, -372), (-372, -300), (-372, -212)], closed=False), INK, LW, g)
            stroke(smooth([(302, -372), (372, -300), (372, -212)], closed=False), INK, LW, g)
        elif val == "wave":
            stroke(smooth([(-302, -372), (-372, -300), (-372, -212)], closed=False), INK, LW, g)
            stroke(smooth([(300, -392), (392, -462), (420, -580)], closed=False), INK, LW, g)


# ================================================================== E  GARY (ancient skeleton, museum exhibit #47)
BONE = "#fbf6e8"
BONE_SH = "#e2d7bd"
SOCKET = "#1d1b22"


class Skeleton(Host):
    """Gary: chibi skeleton in a leopard loincloth with a museum tag on his wrist."""
    FK = dict(L=(-70, -690), R=(70, -690), er=15, by=74, bw=40, M=(0, -566), mw=72, lw=10, eye_col=WHITE)
    LW = 18

    def __init__(self, parent=None, x=960, y=1000, s=0.6, flip=False, eyes="dot", brows="soft", mouth="grin",
                 arms="tag"):
        o = self._root(parent, x, y, s, flip, "gary")
        LW = self.LW
        self.body = b = group(o, name="body")
        for sd in (-1, 1):
            bone(b, (sd * 52, -270), (sd * 66, -140), r=17, w=24, color=BONE, lw=7)
            bone(b, (sd * 66, -140), (sd * 72, -40), r=15, w=20, color=BONE, lw=7)
            foot = smooth([(sd * 52, -46), (sd * 50, -6), (sd * 140, 2), (sd * 162, -16), (sd * 118, -42)])
            shape(foot, BONE, INK, 8, b)
        # ribs + spine + shoulders
        for k in range(3):
            y = -500 + k * 44
            for sd in (-1, 1):
                pts = [(0, y), (sd * 70, y - 16), (sd * 118, y + 18), (sd * 108, y + 44)]
                stroke(smooth(pts, closed=False), INK, 18 + 14, b)
        for k in range(3):
            y = -500 + k * 44
            for sd in (-1, 1):
                pts = [(0, y), (sd * 70, y - 16), (sd * 118, y + 18), (sd * 108, y + 44)]
                stroke(smooth(pts, closed=False), BONE, 18, b)
        for k in range(6):
            shape(rrect(-19, -528 + k * 40, 38, 28, 9), BONE, INK, 7, b)
        bone(b, (-128, -530), (128, -530), r=13, w=18, color=BONE, lw=7)
        # leopard loincloth
        hem = [(130 - k * 32.5, -228 if k % 2 == 0 else -196, "k") for k in range(9)]
        cloth = [(-126, -330, "k"), (126, -330, "k")] + hem
        shape(smooth(cloth), FUR, None, 0, b)
        leopard_spots(b, [(-80, -290, 13), (-20, -262, 11), (40, -300, 14), (92, -250, 10), (-60, -230, 9), (10, -310, 8)], SPOT)
        shape(smooth(cloth), None, INK, 12, b)
        tube([(-130, -330), (0, -340), (130, -330)], "#9b6633", 12, b, lw=5)
        self._init_slots({"arms": (o, arms)})
        # skull
        self.head = group(o, 0, -520, name="head")
        h = group(self.head, 0, 520)
        skull = smooth([(-172, -700), (-162, -796), (-100, -858), (0, -878), (100, -858), (162, -796), (172, -700),
                        (150, -628), (112, -592), (102, -548), (62, -514), (0, -504), (-62, -514), (-102, -548),
                        (-112, -592), (-150, -628)])
        shape(skull, BONE, None, 0, h)
        for sd in (-1, 1):
            shape(smooth([(sd * 160, -660), (sd * 140, -618), (sd * 108, -598), (sd * 128, -640)]), BONE_SH, None, 0, h)
        shape(skull, None, INK, LW, h)
        stroke(smooth([(88, -852), (98, -818), (80, -800), (94, -770)], closed=False), INK, 6, h)
        for sd in (-1, 1):
            shape(smooth([(sd * 22, -690), (sd * 40, -738), (sd * 82, -748), (sd * 120, -716), (sd * 118, -660),
                          (sd * 76, -636), (sd * 34, -652)]), SOCKET, None, 0, h)
        shape(smooth([(0, -650, "k"), (-22, -610), (-12, -600), (0, -610, "k"), (12, -600), (22, -610)]), SOCKET, None, 0, h)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})

    def build_option(self, slot, val, g):
        if slot == "mouth":
            mx, my = self.FK["M"]
            w = self.FK["mw"]
            if val in ("smile", "grin", "flat", "frown", "smirk", "wobble"):
                curve = {"smile": 0.18, "grin": 0.3, "flat": 0.0, "frown": -0.22, "smirk": 0.12, "wobble": 0.0}[val]
                n = 7
                pts = []
                for k in range(n):
                    u = -1 + 2 * k / (n - 1)
                    yy = my + w * curve * (1 - u * u) - w * curve * 0.5
                    if val == "smirk":
                        yy -= u * w * 0.12
                    if val == "wobble":
                        yy += (w * 0.07 if k % 2 else -w * 0.07)
                    pts.append((mx + u * w, yy))
                if val == "grin":
                    up = [(x_, y_ - w * 0.2) for x_, y_ in pts]
                    shape(smooth([(p[0], p[1]) for p in up] + [(p[0], p[1]) for p in reversed(pts)]), WHITE, INK, 8, g)
                    for k in range(1, n - 1):
                        stroke(line((pts[k][0], pts[k][1] - w * 0.2), pts[k]), INK, 6, g)
                    stroke(smooth(pts, closed=False), INK, 8, g)
                else:
                    stroke(smooth(pts, closed=False), INK, 9, g)
                    for k in range(1, n - 1):
                        stroke(line((pts[k][0], pts[k][1] - 13), (pts[k][0], pts[k][1] + 13)), INK, 6, g)
                return
            # open variants: dark gap with upper + lower teeth rows (kept inside the jaw)
            k = {"open": 0.48, "o": 0.42, "laugh": 0.66, "shout": 0.74, "teeth": 0.3}.get(val, 0.5)
            ww = w * (0.45 if val == "o" else 0.86)
            top = my - w * 0.14
            d = smooth([(mx - ww, top, "k"), (mx + ww, top, "k"), (mx + ww * 0.82, my + w * k * 0.62), (mx, my + w * k),
                        (mx - ww * 0.82, my + w * k * 0.62)])
            shape(d, SOCKET, None, 0, g)
            shape(rrect(mx - ww * 0.9, top, ww * 1.8, w * 0.2, 5), WHITE, INK, 5, g)
            for u in (-0.45, 0, 0.45):
                stroke(line((mx + u * ww, top), (mx + u * ww, top + w * 0.2)), INK, 4, g)
            if val != "o":
                yb = my + w * (k - 0.3)
                shape(rrect(mx - ww * 0.5, yb, ww * 1.0, w * 0.15, 5), WHITE, INK, 5, g)
                stroke(line((mx, yb), (mx, yb + w * 0.15)), INK, 4, g)
            shape(d, None, INK, 9, g)
            return
        super().build_option(slot, val, g)

    def build_arms(self, val, g):
        if val == "tag":
            bone(g, (128, -530), (212, -432), r=13, w=18, lw=7)
            bone(g, (212, -432), (270, -548), r=12, w=16, lw=7)
            for k, ang in enumerate((-110, -80, -50)):
                a_ = math.radians(ang)
                stroke(line((270, -560), (270 + math.cos(a_) * 44, -560 + math.sin(a_) * 44)), INK, 14 + 0, g)
                stroke(line((270, -560), (270 + math.cos(a_) * 44, -560 + math.sin(a_) * 44)), BONE, 8, g)
            shape(circle(270, -556, 20), BONE, INK, 7, g)
            bone(g, (-128, -530), (-196, -420), r=13, w=18, lw=7)
            bone(g, (-196, -420), (-186, -310), r=12, w=16, lw=7)
            shape(circle(-186, -300, 18), BONE, INK, 7, g)
            stroke(smooth([(-186, -296), (-196, -262), (-206, -236)], closed=False), "#7a5a3a", 4, g)
            tg = group(g, -214, -196, rot=8)
            shape(poly([(-62, -36), (52, -36), (70, 0), (52, 36), (-62, 36)]), "#f4e2b2", INK, 7, tg)
            shape(circle(46, 0, 7), "#d9c08a", INK, 4, tg)
            text("EXHIBIT", -8, -12, 21, FONT_SANS, INK, parent=tg)
            text("#47", -8, 16, 28, FONT_TITLE, "#b0322a", parent=tg)
        elif val == "rest":
            for sd in (-1, 1):
                bone(g, (sd * 128, -530), (sd * 180, -420), r=13, w=18, lw=7)
                bone(g, (sd * 180, -420), (sd * 186, -310), r=12, w=16, lw=7)
