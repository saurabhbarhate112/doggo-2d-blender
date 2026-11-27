"""Props: weapons, boat, aquarium, net, chain, splash, the dog's big glove hand, crustacean limbs."""
from .core import *
import random

INK = "#111111"


def sword(parent=None, x=0, y=0, s=1.0, rot=0):
    """blade pointing +x from the grip at origin.  ~180 px long"""
    g = group(parent, x, y, s=s, rot=rot)
    shape(poly([(30, -9), (165, -7), (185, 0), (165, 7), (30, 9)]), "#d9dde3", "#3a3a3a", 4, g)
    stroke(line((40, 0), (160, 0)), "#9aa3ad", 3, g)
    shape(rrect(22, -30, 12, 60, 5), "#7b4a26", "#3a2412", 4, g)
    shape(rrect(-30, -7, 54, 14, 6), "#8a5530", "#3a2412", 4, g)
    return g


def shield(parent=None, x=0, y=0, s=1.0):
    """round wooden shield seen from the front, r=60"""
    g = group(parent, x, y, s=s)
    shape(circle(0, 0, 60), "#a8a8a8", "#3a3a3a", 5, g)
    shape(circle(0, 0, 51), "#8a5a35", None, 0, g)
    shape(circle(0, 0, 40), "#9b6a42", None, 0, g)
    shape(circle(0, 0, 11), "#c9c9c9", "#3a3a3a", 4, g)
    return g


def shield_flat(parent=None, x=0, y=0, s=1.0):
    """shield lying on the floor (perspective ellipse)"""
    g = group(parent, x, y, s=s)
    shape(ellipse(0, 0, 66, 26), "#bdbdbd", "#3a3a3a", 4, g)
    shape(ellipse(0, 0, 56, 20), "#8a5a35", None, 0, g)
    shape(ellipse(0, 0, 10, 4), "#d0d0d0", "#3a3a3a", 3, g)
    return g


def boat_side(parent=None, x=0, y=0, s=1.0):
    """small white motor boat, side view, bow to the right.  origin at waterline centre. ~900 wide"""
    g = group(parent, x, y, s=s, name="boat")
    hull = smooth([(-470, -120, "k"), (430, -130, "k"), (470, -170, "k"), (380, 40), (-380, 60), (-450, -40)])
    shape(hull, "#f6f8f8", INK, 8, g)
    shape(smooth([(-445, -40), (400, -10), (370, 40), (-380, 60)]), "#8de0cf", None, 0, g)
    stroke(smooth([(-460, -60), (0, -45), (420, -80)], closed=False), INK, 6, g)
    # cabin
    shape(poly([(-330, -125), (-300, -260), (-40, -260), (40, -125)]), "#f6f8f8", INK, 8, g)
    shape(poly([(-290, -150), (-270, -235), (-170, -235), (-170, -150)]), "#2b2b2b", None, 0, g)
    shape(poly([(-150, -150), (-150, -235), (-50, -235), (5, -150)]), "#2b2b2b", None, 0, g)
    stroke(line((-350, -265), (-20, -265)), INK, 10, g)
    return g


def fishing_rod(parent=None, x=0, y=0, s=1.0, rot=-50, length=420):
    g = group(parent, x, y, s=s, rot=rot)
    stroke(line((0, 0), (length, 0)), "#555", 10, g)
    stroke(line((0, 0), (90, 0)), "#222", 16, g)
    shape(circle(70, 14, 14), "#888", INK, 4, g)
    return g


def chain(parent=None, x=0, y=0, length=600, s=1.0, color="#b8bec6"):
    """vertical chain hanging down from (x,y)"""
    g = group(parent, x, y, s=s)
    n = int(length / 34)
    for i in range(n):
        if i % 2 == 0:
            shape(rrect(-9, i * 34, 18, 44, 9), None, color, 6, g)
        else:
            stroke(line((0, i * 34 - 2), (0, i * 34 + 46)), color, 6, g)
    return g


def net_basket(parent=None, x=0, y=0, s=1.0):
    """hanging net basket (dish + 4 chains converging up).  origin: hook point (top)"""
    g = group(parent, x, y, s=s)
    for ex in (-280, -120, 140, 300):
        stroke(line((0, 0), (ex, 560)), "#555", 4, g)
        for k in range(1, 12):
            t = k / 12
            shape(ellipse(ex * t, 560 * t, 5, 7), None, "#666", 2, g)
    shape(ellipse(0, 575, 300, 50), "#d0d4d8", "#888", 5, g, alpha=0.95)
    for k in range(-5, 6):
        stroke(line((k * 50 - 20, 540), (k * 50 + 20, 610)), "#9aa0a6", 3, g)
        stroke(line((k * 50 + 20, 540), (k * 50 - 20, 610)), "#9aa0a6", 3, g)
    return g


def splash(parent=None, x=0, y=0, s=1.0, color="#a9d3f7"):
    g = group(parent, x, y, s=s)
    shape(smooth([(-260, 0), (-200, -80), (-240, -170), (-140, -110), (-90, -230), (-30, -120), (40, -260), (80, -110),
                  (180, -210), (160, -90), (260, -120), (230, 0)], t=0.7), color, None, 0, g)
    shape(smooth([(-180, 0), (-120, -60), (-60, -40), (0, -110), (60, -40), (140, -70), (180, 0)], t=0.8), "#ffffff", None, 0, g)
    for dx, dy, r in ((-280, -230, 16), (240, -260, 12), (40, -320, 14), (-120, -300, 10)):
        shape(circle(dx, dy, r), color, None, 0, g)
    return g


def aquarium(parent=None, x=0, y=0, s=1.0, cracked=False, leaking=False, ruins=True):
    """fish tank on a wooden cabinet, ~470x400.  origin: top-left of the glass."""
    from .bgs import kelp_clump, branch_coral
    g = group(parent, x, y, s=s, name="aquarium")
    W_, H_ = 470, 260
    shape(rect(0, 0, W_, H_), Grad([(0, "#6ab8f8"), (1, "#2a86ef")], (0, 0), (0, H_)), None, 0, g)
    with clipping(None):
        kelp_clump(g, 60, 250, 5, 80, (110, 190), seed=21)
        kelp_clump(g, 420, 250, 5, 80, (110, 190), seed=22)
    if ruins:
        shape(poly([(110, 250), (110, 120), (135, 90), (160, 95), (165, 70), (190, 70), (190, 120), (380, 120),
                    (380, 250)]), "#f2dfc4", "#d2b993", 3, g)
        for i in range(7):
            shape(rrect(205 + i * 24, 140, 12, 20, 6), "#c4a27a", None, 0, g)
            shape(rrect(205 + i * 24, 180, 12, 20, 6), "#c4a27a", None, 0, g)
        shape(rrect(130, 140, 14, 24, 7), "#c4a27a", None, 0, g)
        branch_coral(g, 170, 120, 0.35)
        branch_coral(g, 330, 120, 0.3, "#e78ad0")
    shape(rect(0, 225, W_, 35), "#f2dcc0", None, 0, g)
    shape(rect(0, 0, W_, H_), None, "#c9c9c9", 6, g)
    shape(rect(0, -14, W_, 16), "#f4f4f4", "#c9c9c9", 4, g)
    shape(rect(0, H_, W_, 170), "#b06f50", "#8e5638", 6, g)
    if cracked:
        cracks(g, W_ - 30, 120, 0.5, color="#ffffff")
    if leaking:
        shape(smooth([(W_ - 20, 120), (W_ + 20, 180), (W_ + 45, 300), (W_ + 55, 420), (W_ + 35, 420), (W_ + 20, 300),
                      (W_ - 10, 160)], t=0.8), "#2f8de8", None, 0, g)
        shape(ellipse(W_ + 50, 430, 60, 10), "#2f8de8", None, 0, g)
    return g


def cracks(parent=None, x=0, y=0, s=1.0, color="#ffffff", seed=3, rings=2, n=9, r=160, w=6):
    """spider-web glass crack"""
    rnd = random.Random(seed)
    g = group(parent, x, y, s=s)
    angs = sorted(rnd.uniform(0, 360) for _ in range(n))
    for a in angs:
        pts = [(0, 0)]
        rr = 0
        for k in range(4):
            rr += r / 4 * rnd.uniform(0.7, 1.3)
            aa = math.radians(a + rnd.uniform(-10, 10))
            pts.append((math.cos(aa) * rr, math.sin(aa) * rr))
        stroke(poly(pts, closed=False), color, w, g)
    for k in range(1, rings + 1):
        rr = r * k / (rings + 1)
        for i, a in enumerate(angs):
            b = angs[(i + 1) % len(angs)]
            if rnd.random() < 0.75:
                p = (math.cos(math.radians(a)) * rr, math.sin(math.radians(a)) * rr)
                q = (math.cos(math.radians(b)) * rr * rnd.uniform(.9, 1.1), math.sin(math.radians(b)) * rr * rnd.uniform(.9, 1.1))
                stroke(line(p, q), color, w * 0.7, g)
    return g


def big_hand(parent=None, x=0, y=0, s=1.0):
    """white gloved open palm (seen from the side) holding things; origin at palm centre"""
    g = group(parent, x, y, s=s)
    shape(smooth([(-300, 0), (-200, -40), (150, -40), (330, -20), (330, 40), (150, 60), (-260, 60)]), "#ffffff", "#cfcfcf", 8, g)
    for i, fx in enumerate((-160, -60, 40, 140)):
        shape(smooth([(fx - 40, 0), (fx + 40, 0), (fx + 50, 90), (fx + 20, 120), (fx - 30, 115), (fx - 45, 80)]),
              "#ffffff", "#cfcfcf", 8, g)
        stroke(smooth([(fx - 15, 70), (fx + 5, 60), (fx + 25, 70)], closed=False), "#d8d8d8", 5, g)
    return g


# ------------------------------------------------------------ crustacean limbs (for 'specialised limbs')
def limb_claw(parent=None, x=0, y=0, s=1.0, rot=0, color="#f07a35", dark="#c85a20"):
    """lobster/crab claw on a short arm; arm base at origin, claw points left"""
    g = group(parent, x, y, s=s, rot=rot)
    shape(smooth([(0, -18), (-90, -26), (-140, -20), (-140, 20), (-90, 24), (0, 18)]), color, INK, 8, g)
    shape(smooth([(-120, -60), (-200, -90), (-300, -70), (-330, -10), (-260, -20), (-200, -10), (-150, 30), (-110, 30)]),
          color, INK, 9, g)
    shape(smooth([(-160, 20), (-240, 30), (-320, 20), (-300, 60), (-200, 70), (-140, 45)]), color, INK, 9, g)
    for k in range(5):
        shape(poly([(-215 - k * 18, -12), (-224 - k * 18, 6), (-206 - k * 18, 4)]), "#ffffff", None, 0, g)
    for (cx, cy) in ((-170, -60), (-230, -70), (-200, -40), (-260, -50)):
        shape(circle(cx, cy, 5), dark, None, 0, g)
    return g


def limb_club(parent=None, x=0, y=0, s=1.0, rot=0):
    g = group(parent, x, y, s=s, rot=rot)
    from .creatures import M_RED, M_RED_L
    tube = smooth([(0, -26), (-170, -40), (-200, -20), (-200, 20), (-170, 30), (0, 26)])
    shape(tube, M_RED, None, 0, g)
    for k in range(4):
        shape(rect(-40 - k * 42, -40, 18, 80), M_RED_L, None, 0, g)
    shape(tube, None, INK, 9, g)
    shape(circle(-235, -40, 62), "#f0306a", INK, 10, g)
    shape(circle(-250, -60, 22), M_RED_L, None, 0, g, alpha=0.7)
    return g


def limb_hook(parent=None, x=0, y=0, s=1.0, rot=0, color="#f2f0d0"):
    """slender spearing appendage with a curved hooked tip (pale)"""
    g = group(parent, x, y, s=s, rot=rot)
    shape(smooth([(0, -12), (-140, -20), (-150, -120), (-170, -230), (-150, -260), (-135, -200), (-120, -110),
                  (-110, -10), (0, 14)]), color, "#4a5c38", 8, g)
    shape(smooth([(-150, -250), (-110, -270), (-80, -220), (-112, -240), (-140, -225)]), "#e8e4b8", "#4a5c38", 7, g)
    return g


def limb_feather(parent=None, x=0, y=0, s=1.0, rot=0):
    """feathery filter-feeding cirrus (barnacle leg)"""
    g = group(parent, x, y, s=s, rot=rot)
    spine = [(0, 0), (-120, -20), (-220, -110), (-260, -220), (-240, -300), (-200, -310)]
    sp = smooth(spine, closed=False)
    pts = geo_points(sp, 10)
    for i, p in enumerate(pts[2:]):
        a = math.atan2(p[1] - pts[i + 1][1], p[0] - pts[i + 1][0]) + math.pi / 2
        L = 60
        stroke(line(p, (p[0] + math.cos(a) * L, p[1] + math.sin(a) * L)), "#d9d9d9", 3, g)
        stroke(line(p, (p[0] - math.cos(a) * L * 0.5, p[1] - math.sin(a) * L * 0.5)), "#d9d9d9", 3, g)
    stroke(sp, INK, 16, g)
    stroke(sp, "#efe8c8", 7, g)
    return g


def limb_cannon(parent=None, x=0, y=0, s=1.0, rot=0, glow=True):
    """pistol-shrimp style 'cannon' arm: gray segmented tube with a glowing muzzle (left)"""
    g = group(parent, x, y, s=s, rot=rot)
    if glow:
        shape(circle(-300, 0, 230), Grad([(0, "#8ff7ff", 0.85), (0.35, "#5be7ff", 0.45), (1, "#5be7ff", 0.0)], (-300, 0),
                                         radial=True, r=230), None, 0, g)
    shape(smooth([(0, -30), (-120, -38), (-130, 38), (0, 30)]), "#e9eef0", INK, 7, g)
    for k in range(6):
        shape(rrect(-140 - k * 16, -44, 14, 88, 5), "#4a5560", INK, 4, g)
    shape(rrect(-250, -56, 40, 112, 12), "#cfe2e8", INK, 7, g)
    if glow:
        shape(circle(-300, 0, 60), Grad([(0, "#ffffff"), (0.6, "#e8ffff"), (1, "#7befff", 0.0)], (-300, 0), radial=True, r=80),
              None, 0, g)
    return g


def limb_spear(parent=None, x=0, y=0, s=1.0, rot=0, length=420):
    """long striped (brown/cream) spearer arm used for 'stabby stabby'"""
    g = group(parent, x, y, s=s, rot=rot)
    L = length
    tube = smooth([(0, -16), (-L * .5, -24), (-L, -14), (-L - 40, 0), (-L, 14), (-L * .5, 24), (0, 16)])
    shape(tube, "#f3dfc5", None, 0, g)
    for k in range(int(L / 60)):
        shape(rect(-30 - k * 60, -26, 22, 52), "#8b6a4f", None, 0, g)
    shape(tube, None, INK, 7, g)
    return g


def spear_claw_icon(parent=None, x=0, y=0, s=1.0):
    """the 'SPEAR' icon: curled striped arm with spiky barbed edge"""
    g = group(parent, x, y, s=s)
    shape(smooth([(-120, -60), (-60, -110), (20, -100), (70, -40), (60, 40), (10, 70), (-60, 60), (-30, 20), (0, -20),
                  (-40, -40), (-90, 10), (-110, 40), (-160, 40), (-180, -40, "k"), (-160, 10), (-150, -40, "k"),
                  (-130, 10)]), "#f6e2c8", INK, 10, g)
    for k in range(3):
        stroke(smooth([(-30 + k * 22, -100 + k * 10), (10 + k * 14, -60 + k * 15), (20 + k * 6, 0 + k * 10)], closed=False),
               "#8b6a4f", 18, g)
    shape(smooth([(-120, -60), (-60, -110), (20, -100), (70, -40), (60, 40), (10, 70), (-60, 60), (-30, 20), (0, -20),
                  (-40, -40), (-90, 10), (-110, 40), (-160, 40), (-180, -40, "k"), (-160, 10), (-150, -40, "k"),
                  (-130, 10)]), None, INK, 10, g)
    return g


def club_icon(parent=None, x=0, y=0, s=1.0):
    from .creatures import M_RED, M_RED_L
    g = group(parent, x, y, s=s)
    gm = smooth([(-90, -60), (-20, -110), (70, -100), (90, -30), (40, 30), (20, 100), (-50, 110), (-80, 60), (-50, -10)])
    shape(gm, "#ff3f6c", None, 0, g)
    for k in range(3):
        stroke(smooth([(-80 + k * 30, -70 + k * 10), (0 + k * 20, -90 + k * 30), (70, -60 + k * 40)], closed=False), M_RED_L, 22, g)
    shape(circle(-10, 70, 45), "#ff5f85", None, 0, g)
    shape(gm, None, INK, 11, g)
    stroke(line((-15, 40), (40, -40)), INK, 11, g)
    return g
