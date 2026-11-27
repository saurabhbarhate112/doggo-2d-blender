"""Style-only version: same narration (0:00-3:00) and the same visual language, but every shot is an
original composition (new layouts, gags and info-graphics) built from the shared asset library.
Cuts are placed on the narration's word timestamps (Groq whisper)."""
from doggo.core import *
from doggo.chars import Dog, Stickman
from doggo.creatures import (MantisFront, MantisSide, MantisTop, MantisEyesBig, MantisFaceClose, ClubArm, M_RED, M_RED_L)
from doggo.sealife import (CrabSide, CrabFront, Lobster, Shrimp, Isopod, LobsterDiagram, Zoea, Egg, Fish, Manta,
                           SpiderCrabSilhouette)
from doggo import bgs, props, fx, ui
import random

INK = "#111111"
GRAY_DOG = dict(color="#8d949c", ink="#141b26", collar="#8e1a20")


def pop(ob, t, s=1.0, ease="back", d=0.22):
    show(ob, T(t))
    key(ob, T(t), s=s * 0.6, ease=ease)
    key(ob, T(t + d), s=s)


def stick_gear(st, sword_rot=-5):
    props.shield(st.root, -70, -150, 0.8)
    return props.sword(st.root, 80, -170, 1.0, rot=sword_rot)


def burst_text(s, x, y, size=150, fill="#ffde1a", rot=-6, parent=None):
    g = group(parent, x, y, rot=rot)
    text(s, 0, 0, size, FONT_TITLE, fill, INK, size * 0.09, g)
    return g


# ------------------------------------------------------------------ 0:00
def a_hello():
    bgs.white()
    d = Dog(None, 960, 930, 0.8, arms="wave", eyes="closed", mouth="open")
    d.set(0.6, arms="chest", eyes="dot", mouth="smile")
    d.set(1.2, arms="wave", mouth="open")
    d.set(1.8, arms="chest", mouth="smile")
    key(d.head, T(0), rot=-6, ease="const"); key(d.head, T(0.6), rot=4, ease="const"); key(d.head, T(1.2), rot=-6, ease="const")


def a_crab_sized():
    bgs.white()
    st = Stickman(None, 620, 860, 1.0, eyes="dot", mouth="smile")
    key(st.root, T(0.35), s=1.0, ease="back"); key(st.root, T(0.7), s=0.32)
    st.set(0.7, eyes="wide", mouth="o")
    pf = fx.sparkle(None, 620, 700, 60)
    show(pf, T(0.35), T(0.75))
    CrabSide(None, 760, 860, 0.22)
    Dog(None, 1400, 860, 0.5, eyes="closed", mouth="smile", arms="present")


def a_wonder():
    bgs.ruins_underwater()
    st = Stickman(None, 960, 960, 0.9, eyes="dot", mouth="flat", arms="fight")
    stick_gear(st)
    cam(T(0), 960, 540, 1.0, ease="lin"); cam(T(1.7), 960, 700, 1.5)


def a_crustiest():
    bgs.ruins_underwater(dim=True)
    shape(rect(-100, -100, 2120, 1300), "#050b2a", alpha=0.45)
    with mono("#06070d"):
        SpiderCrabSilhouette(None, 960, 520, 0.55)
        Lobster(None, 330, 780, 0.6)
        CrabSide(None, 1600, 760, 0.8)
        Shrimp(None, 1250, 700, 0.5)
        Isopod(None, 650, 730, 0.5)
        MantisFront(None, 960, 760, 0.5)
    for (x, y) in ((300, 330), (330, 330), (1585, 600), (1625, 600), (935, 520), (985, 520), (1170, 560), (590, 640)):
        e = shape(circle(x, y, 9), "#fff27a")
        show(e, T(random.Random(x).uniform(0.2, 1.4)))
    st = Stickman(None, 960, 1060, 0.7, eyes="worried", mouth="wobble", arms="fight")
    stick_gear(st)


def a_no():
    bgs.solid("#ffffff")
    fx.speed_lines(None, 960, 540, 40, 420, 1500, "#ff3b3b", seed=4)
    st = Stickman(None, 960, 1600, 2.8, eyes="wide", mouth="scream", arms="up")
    shake(T(0), T(1.3), 16)


def a_find_out():
    bgs.sea_surface(horizon=300)
    d = Dog(None, 900, 700, 0.4, arms="lift", eyes="closed", mouth="grin")
    hand = (900 + (-40 - 385) * 0.4, 700 + (120 - 945) * 0.4)
    boat = props.boat_side(None, 700, 760, 1.4)
    st = Stickman(None, hand[0], hand[1] + 95, 0.32, eyes="wide", mouth="o", arms="up", legs="float")
    key(st.root, T(1.7), hand[0], hand[1] + 95, ease="in"); key(st.root, T(2.6), hand[0] - 60, 900)
    d.set(1.7, arms="wave")
    sp = props.splash(None, hand[0] - 60, 860, 0.7)
    show(sp, T(2.6))
    key(boat, T(0), rot=0, ease="inout"); key(boat, T(1.8), rot=-1.2, ease="inout"); key(boat, T(3.7), rot=0.5)


def a_opponent():
    bgs.ruins_underwater()
    eyes = group()
    for x in (1240, 1300):
        shape(circle(x, 600, 14), "#ff5fc8", parent=eyes)
        fx.glow(eyes, x, 600, 40, "#ff5fc8", 0.6)
    show(eyes, T(1.6))
    bgs.kelp_clump(None, 1270, 900, 10, 380, (300, 520), seed=41)
    st = Stickman(None, 600, 1000, 1.0, eyes="side", mouth="flat", arms="fight")
    stick_gear(st)
    st.set(1.6, eyes="worried", mouth="wobble")
    shape(rect(-100, -100, 2120, 1300), Grad([(0, "#000000", 0.0), (0.7, "#000000", 0.0), (1, "#000000", 0.45)], (960, 540),
                                              radial=True, r=1200))


def a_vs():
    shape(poly([(-100, -100), (1060, -100), (860, 1200), (-100, 1200)]), "#2b7cf0")
    shape(poly([(1060, -100), (2020, -100), (2020, 1200), (860, 1200)]), "#ff3f7a")
    fx.speed_lines(None, 420, 600, 26, 300, 1400, "#5aa0ff", seed=2)
    fx.speed_lines(None, 1500, 600, 26, 300, 1400, "#ff7aa2", seed=3)
    stroke(line((1060, -100), (860, 1200)), "#ffffff", 26)
    st = Stickman(None, 440, 1000, 1.25, eyes="angry", mouth="grit", arms="fight", legs="wide")
    stick_gear(st)
    m = MantisFront(None, 1500, 1000, 0.95)
    key(st.root, T(0), 200, 1000, ease="out"); key(st.root, T(0.35), 440, 1000)
    key(m.root, T(0), 1760, 1000, ease="out"); key(m.root, T(0.35), 1500, 1000)
    vs = burst_text("VS", 960, 560, 240, "#ffde1a", -8)
    pop(vs, 0.35)
    t = ui.title(["CHALLENGER 1"], None, 960, 110, 120)
    pop(t.root, 0.15)
    lab = text("MANTIS SHRIMP", 1500, 1030, 70, FONT_TITLE, "#ffffff", INK, 6)
    pop(lab, 1.5)


def a_ruler():
    bgs.white()
    m = MantisSide(None, 1040, 640, 0.75)
    r = group(None, 560, 760)
    shape(rrect(0, 0, 1000, 110, 10), "#ffd65a", INK, 7, r)
    for i in range(8):
        stroke(line((70 + i * 123, 0), (70 + i * 123, 50)), INK, 6, r)
        text(str(i), 70 + i * 123, 78, 34, FONT_SANS, INK, parent=r)
    for i in range(14):
        stroke(line((70 + i * 61.5, 0), (70 + i * 61.5, 28)), INK, 4, r)
    pop(r, 0.2)
    arrow = group()
    stroke(line((630, 900), (1475, 900)), "#ff2b6e", 8, arrow)
    for sx, x in ((1, 630), (-1, 1475)):
        stroke(poly([(x + sx * 30, 880), (x, 900), (x + sx * 30, 920)], closed=False), "#ff2b6e", 8, arrow)
    show(arrow, T(2.0))
    lab = text('7 in  ≈  18 cm', 1052, 980, 64, FONT_SANS, "#ff2b6e")
    pop(lab, 2.1)


def a_colorful():
    bgs.white()
    ui.photo_card("mantis_peacock", "PEACOCK MANTIS SHRIMP", "Odontodactylus scyllarus", None, 760, 420, 1000)
    d = Dog(None, 1620, 900, 0.45, arms="point", eyes="dot", brows="raised")
    for i, c in enumerate(("#ff2b6e", "#12c595", "#1a8cff", "#ffde1a")):
        sp = fx.sparkle(None, 360 + i * 300, 120 + (i % 2) * 40, 34, c)
        pop(sp, 1.4 + i * 0.25)


def a_dont_fool():
    bgs.white()
    d = Dog(None, 960, 1900, 1.9, arms="none", eyes="side", brows="worried", mouth="flat")
    d.set(1.2, eyes="dot", brows="raised", mouth="o")


def a_weapons():
    bgs.solid("#3a0a1c")
    shape(circle(960, 520, 1100), Grad([(0, "#c4163f"), (1, "#3a0a1c")], (960, 520), radial=True, r=1000))
    fx.speed_lines(None, 960, 520, 36, 520, 1600, "#ff6b8e", seed=8)
    f = MantisFaceClose(None, 960, 660, 0.85)
    key(f.root, T(0), s=0.8, ease="lin"); key(f.root, T(4.7), s=0.92)
    for e in f.eyes:
        g = fx.glow(e, 0, 0, 110, "#ff9bd8", 0.6)
        show(g, T(2.4))


def a_burrow_section():
    shape(rect(-100, -100, 2120, 500), Grad([(0, "#6fb3f6"), (1, "#2f8df0")], (0, 0), (0, 430)))
    shape(smooth([(-100, 420), (600, 400), (1300, 430), (2020, 410), (2020, 1200), (-100, 1200)]), "#e3c39a")
    for k in range(5):
        stroke(smooth([(-100, 520 + k * 120), (700, 500 + k * 125), (2020, 530 + k * 118)], closed=False), "#d6b286", 8)
    tunnel = smooth([(520, 380), (620, 380), (640, 700), (760, 880), (1100, 900), (1300, 820), (1380, 600), (1420, 380),
                     (1520, 380), (1480, 700), (1380, 920), (1120, 1000), (720, 990), (560, 780)])
    shape(tunnel, "#2a2015", "#b48a5a", 10)
    m = MantisSide(None, 1000, 975, 0.42)
    lab = text("BURROW", 960, 160, 90, FONT_TITLE, "#ffffff", INK, 7)
    pop(lab, 0.4)
    cam(T(0), 960, 540, 1.0, ease="lin"); cam(T(2.8), 1000, 760, 1.35)


def a_eyes_indep():
    bgs.ruins_underwater(None, -960, -1940, 3.2)
    e = MantisEyesBig(None, 960, 1140, 0.95)
    rnd = random.Random(5)
    t = 0.0
    while t < 4.3:
        key(e.eyeL, T(t), rot=rnd.uniform(-40, 30), ease="const")
        key(e.eyeR, T(t + 0.12), rot=rnd.uniform(-30, 40), ease="const")
        t += 0.55


def a_lock():
    bgs.ruins_underwater(None, -400, -500, 1.5)
    st = Stickman(None, 960, 870, 0.55, eyes="dot", mouth="flat", arms="fight")
    stick_gear(st)
    blur_below(10)
    with layer("fg"):
        br = fx.brackets(None, 960, 760, 1400, 900, "#ffffff", 9, 90)
        key(br, T(0), s=1.0, ease="out"); key(br, T(0.9), s=0.42)
        show(br, None, T(1.1))
        tb = fx.target_box(None, 960, 760, 560, 400, "#46f01c", "TARGET LOCKED", 8)
        show(tb, T(1.1))
        ui.caption("MANTIS VISION", None, 1000, 64, "#ffffff", 0.85)


def a_three_ms():
    bgs.white()
    g = group(None, 520, 520)
    shape(circle(0, 0, 230), "#ffffff", INK, 16, g)
    shape(rect(-30, -290, 60, 50), INK, None, 0, g)
    hand = group(g)
    stroke(line((0, 0), (0, -190)), "#ff2b6e", 14, hand)
    for f in range(0, 80, 2):
        key(hand, T(f / 24), rot=f * 25, ease="const")
    text("0.003 s", 520, 860, 96, FONT_SANS, INK)
    m = MantisSide(None, 1480, 800, 0.55)
    arm = ClubArm(None, 1690, 670, 520, thick=40, club_r=45)
    show(arm.root, T(1.5))
    key(arm.root, T(1.5), sx=0.1, sy=1, ease="expo"); key(arm.root, T(1.65), s=1.0)


def a_bullet():
    bgs.white()
    for y, c in ((330, "#eef3ff"), (750, "#fff0f3")):
        shape(rrect(80, y - 170, 1760, 340, 40), c)
    b = group(None, 0, 330)
    shape(smooth([(-120, -40), (60, -40), (130, 0), (60, 40), (-120, 40)]), "#c9a24a", INK, 8, b)
    shape(rect(-170, -40, 60, 80), "#b08a3a", INK, 8, b)
    for k in range(4):
        stroke(line((-200 - k * 40, -25 + k * 16), (-420 - k * 60, -25 + k * 16)), "#9aa3ad", 6, b)
    arm = ClubArm(None, 0, 750, 260, thick=50, club_r=60, rot=180)
    for o, y in ((b, 330), (arm.root, 750)):
        key(o, T(0.3), -300, y, ease="lin"); key(o, T(2.4), 2300, y)
    text("BULLET", 300, 200, 60, FONT_SANS, "#7d8794")
    text("CLUB", 300, 620, 60, FONT_SANS, "#ff2b6e")
    eq = burst_text("≈", 960, 540, 200, "#ffffff")
    pop(eq, 2.0)


def a_clubs_label():
    bgs.white()
    arm = ClubArm(None, 1500, 560, 700, thick=80, club_r=120)
    key(arm.root, T(0), sx=0.2, sy=1.0, ease="back"); key(arm.root, T(0.4), s=1.0)
    lab = ui.label("club", 560, 330, "left", size=60, lead=80)
    stroke(line((560, 330), (680, 440)), INK, 4)
    pop(lab, 0.9)


def a_newtons():
    bgs.white()
    d = Dog(None, 1500, 860, 0.5, eyes="dot", arms="chest")
    vals = ["0", "250", "600", "950", "1200", "1400", "1500"]
    for i, v in enumerate(vals):
        t = text(v + " N", 640, 520, 190, FONT_SANS, INK if i < len(vals) - 1 else "#ff2b6e")
        show(t, T(1.3 + i * 0.25), T(1.55 + i * 0.25) if i < len(vals) - 1 else None)
    d.set(2.9, eyes="wide", brows="none", arms="shrug")
    ring = fx.impact_ring(None, 640, 520, 330, "#ff2b6e", 12)
    show(ring, T(4.3), T(4.8))
    shake(T(4.3), T(4.9), 14)


def a_glass():
    bgs.white()
    aq = props.aquarium(None, 500, 220, 1.95)
    m = MantisSide(None, 1100, 680, 0.35, flip=True)
    cr = props.cracks(None, 1340, 520, 1.0, "#ffffff", seed=8, r=200, w=7)
    show(cr, T(1.25))
    leak = shape(smooth([(1400, 560), (1460, 640), (1480, 900), (1490, 1100), (1460, 1100), (1440, 900), (1400, 640)], t=0.8),
                 "#2f8de8")
    show(leak, T(2.6))
    arm = ClubArm(None, 1150, 610, 200, thick=36, club_r=40, rot=180)
    show(arm.root, T(1.1), T(1.5))
    shake(T(1.2), T(1.6), 10)


def a_dude():
    bgs.white()
    fx.speed_lines(None, 960, 500, 36, 520, 1500, "#e9e9e9", seed=6)
    d = Dog(None, 960, 1900, 1.9, arms="none", eyes="angry", brows="angry", mouth="shout")
    shake(T(0.1), T(1.4), 12)


def a_instakill():
    bgs.ruins_underwater()
    st = Stickman(None, 1100, 1000, 1.0, eyes="dead", mouth="open", arms="flail", legs="float")
    m = MantisFront(None, 520, 960, 0.62)
    arm = ClubArm(None, 600, 780, 360, thick=55, club_r=65, rot=180)
    ko = burst_text("K.O.", 1350, 380, 230, "#ff2b2b", -8)
    pop(ko, 0.4)
    key(st.root, T(0), 1100, 1000, rot=0, ease="out"); key(st.root, T(1.2), 1700, 600, rot=70)
    ghost = Stickman(None, 1100, 900, 0.8, eyes="closed", mouth="smile", arms="up", legs="float")
    set_alpha(ghost.root, 0.45)
    key(ghost.root, T(1.2), 1100, 900, ease="lin"); key(ghost.root, T(3.6), 1100, 300)
    show(ghost.root, T(1.2))


def a_chance():
    bgs.white()
    st = Stickman(None, 1500, 900, 0.95, eyes="wide", mouth="smile", arms="down")
    bar = group(None, 200, 480)
    shape(rrect(0, 0, 900, 120, 60), "#eeeeee", INK, 8, bar)
    fill = shape(rrect(8, 8, 90, 104, 52), "#3ad15a", None, 0, bar)
    key(fill, T(0.3), sx=0.0, sy=1, ease="out"); key(fill, T(0.9), s=1.0)
    text("SURVIVAL CHANCE", 650, 400, 54, FONT_SANS, INK)
    t = text("small", 650, 680, 60, FONT_HAND, "#3ad15a")
    pop(t, 1.0)


def a_forwards():
    bgs.sand_topdown()
    m = MantisTop(None, 1300, 540, 1.1)
    cone = fx.gradient_cone(None, 1040, 540, 900, 280)
    key(cone, T(0.2), sx=0.0, sy=0.3, ease="out"); key(cone, T(0.8), s=1.0)
    for sg in (-1, 1):
        safe = shape(rrect(1100, 540 + sg * 330 - 110, 420, 220, 40), "#3ad15a", None, 0, alpha=0.35)
        show(safe, T(1.4))
    t = text("DANGER", 520, 540, 80, FONT_SANS, "#ffffff")
    pop(t, 0.9)


def a_dodge():
    bgs.sand_topdown()
    m = MantisTop(None, 1300, 540, 1.1)
    for sg in (-1, 1):
        shape(rrect(1100, 540 + sg * 330 - 110, 420, 220, 40), "#3ad15a", None, 0, alpha=0.35)
    st = group(None, 520, 540)
    shape(circle(0, 0, 46), "#ffffff", INK, 7, st)
    props.shield(st, 30, -45, 0.35)
    key(st, T(0.3), 520, 540, rot=0, ease="inout"); key(st, T(1.2), 1150, 880, rot=360)
    windup = text("winding up...", 1300, 260, 54, FONT_HAND, INK)
    pop(windup, 0.3)


def a_counter():
    bgs.ruins_underwater(None, -500, -700, 1.6)
    m = MantisFront(None, 760, 1120, 0.9)
    arm = ClubArm(None, 650, 820, 700, thick=70, club_r=80)
    st = Stickman(None, 1420, 1080, 1.2, eyes="angry", mouth="grit", arms="fight", legs="wide", flip=True)
    sw = stick_gear(st)
    for k in range(5):
        key(sw, T(0.3 + k * 0.5), x=80, ease="const"); key(sw, T(0.55 + k * 0.5), x=150, ease="const")
    hit = fx.starburst(None, 1080, 900, 0.25, seed=9)
    show(hit, T(1.2))


def a_part_one():
    bgs.white()
    d = Dog(None, 1450, 860, 0.5, eyes="dot", arms="present", brows="raised")
    t = ui.title(["PART 1 / 2"], None, 620, 480, 140)
    pop(t.root, 0.5)


def a_vaporize():
    bgs.ruins_underwater(None, -900, -1000, 2.1)
    arm = ClubArm(None, 2100, 560, 1100, thick=90, club_r=120, glow=True)
    key(arm.root, T(0), sx=0.4, sy=1, ease="expo"); key(arm.root, T(0.35), s=1.0)
    for k in range(4):
        rg = shape(circle(740, 560, 140), None, "#ffffff", 7, alpha=0.8)
        show(rg, T(0.8 + k * 0.6))
        key(rg, T(0.8 + k * 0.6), s=0.4, ease="out"); key(rg, T(1.6 + k * 0.6), s=2.0)
        fade(rg, T(0.8 + k * 0.6), T(1.6 + k * 0.6), 0.9, 0.0)
    p = fx.particles(None, 700, 520, 30, 240, "#ffffff", (4, 8), seed=12)
    pop(p, 1.8)


def a_bubble_forms():
    bgs.ruins_underwater(None, -1500, -1650, 2.4)
    blur_below(8)
    with layer("fg"):
        ClubArm(None, 2500, 560, 900, thick=110, club_r=170, glow=True)
        b = fx.bubble(None, 900, 560, 240)
        key(b, T(0.2), s=0.05, ease="out"); key(b, T(1.0), s=1.0)
        for k, (dx, dy) in enumerate(((-360, -260), (360, -260), (-360, 260))):
            a = group(None, 900 + dx, 560 + dy)
            stroke(line((0, 0), (-dx * 0.35, -dy * 0.35)), "#ffffff", 10, a)
            show(a, T(1.6))
        lp = text("LOW PRESSURE", 900, 180, 60, FONT_SANS, "#ffffff")
        pop(lp, 1.6)
        ui.caption("CAVITATION BUBBLE", None, 1010, 64, "#ffffff", 0.9)


def a_collapse():
    bgs.ruins_underwater(None, -1500, -1650, 2.4)
    blur_below(8)
    with layer("fg"):
        b = fx.bubble(None, 900, 560, 240)
        key(b, T(0), s=1.0, ease="lin"); key(b, T(1.8), s=0.85, ease="in"); key(b, T(3.3), s=0.03)
        t = text("0.0001 s", 900, 960, 80, FONT_SANS, "#ffffff")
        pop(t, 0.6)
    cam(T(0), 900, 560, 1.0, ease="in"); cam(T(3.3), 900, 560, 1.6)


def a_shockwave():
    bgs.ruins_underwater()
    ex = fx.starburst(None, 520, 640, 1.0)
    key(ex, T(0), s=0.2, ease="out"); key(ex, T(0.4), s=1.1)
    for k in range(3):
        rg = shape(circle(520, 640, 200), None, "#ffffff", 14)
        key(rg, T(0.2 + k * 0.4), s=0.3, ease="out"); key(rg, T(1.6 + k * 0.4), s=6.0)
        fade(rg, T(0.2 + k * 0.4), T(1.6 + k * 0.4), 1.0, 0.0)
    st = Stickman(None, 1400, 1000, 1.0, eyes="wide", mouth="scream", arms="fight")
    stick_gear(st)
    st.set(1.0, eyes="spiral", arms="flail", legs="float")
    key(st.root, T(1.0), 1400, 1000, rot=0, ease="out"); key(st.root, T(2.6), 1750, 520, rot=80)
    shake(T(0.1), T(1.2), 24)


def a_stunned():
    bgs.ruins_underwater()
    st = Stickman(None, 1200, 1000, 1.0, eyes="spiral", mouth="wobble", arms="down", legs="sit")
    stars = group(None, 1200, 560)
    for k in range(3):
        fx.sparkle(stars, math.cos(k * 2.1) * 120, math.sin(k * 2.1) * 30, 26)
    for f in range(0, 120, 3):
        key(stars, T(f / 24), rot=f * 6, ease="lin")
    m = MantisFront(None, 520, 960, 0.62)
    arm = ClubArm(None, 600, 780, 520, thick=55, club_r=65, rot=180)
    show(arm.root, T(4.4))
    key(arm.root, T(4.4), sx=0.2, sy=1, ease="expo"); key(arm.root, T(4.55), s=1.0)
    st.set(4.5, eyes="dead", mouth="scream", arms="flail", legs="float")
    key(st.root, T(4.5), 1200, 1000, rot=0, ease="out"); key(st.root, T(5.6), 2300, 200, rot=200)
    show(stars, None, T(4.5))


def a_species():
    bgs.white()
    for x, c, lab in ((560, "#ffe1ea", "CLUB"), (1360, "#f6ead9", "SPEAR")):
        g = group(None, x, 520)
        shape(rrect(-330, -380, 660, 760, 50), c, None, 0, g)
        text(lab, 0, 280, 90, FONT_SANS, INK, parent=g)
        pop(g, 0.2 if lab == "CLUB" else 2.8)
    props.club_icon(None, 560, 420, 1.3)
    sp = props.spear_claw_icon(None, 1380, 420, 1.3)
    show(sp, T(2.8))


def a_bonk():
    bgs.white()
    st = Stickman(None, 700, 900, 1.0, eyes="angry", mouth="grit", arms="down", legs="wide")
    spear = props.limb_spear(None, 1500, 650, 1.0, length=560)
    show(spear, None, T(1.75))
    for k in range(7):
        key(spear, T(k * 0.24), x=1500, ease="const"); key(spear, T(k * 0.24 + 0.12), x=1580, ease="const")
    sts = text("stabby stabby", 1250, 300, 80, FONT_HAND, "#8b6a4f")
    show(sts, T(0.3), T(1.75))
    club = props.limb_club(None, 1300, 420, 1.1, rot=60)
    show(club, T(1.85))
    key(club, T(1.85), rot=80, ease="out"); key(club, T(2.05), rot=25)
    b = burst_text("BONK!", 1150, 260, 200, "#ff3f6c", 6)
    pop(b, 2.0)
    st.set(2.05, eyes="spiral", mouth="open")


def a_collection():
    bgs.solid("#f4efe6")
    for i in range(13):
        c, r = i % 5, i // 5
        x, y = 240 + c * 360, 200 + r * 340
        g = group(None, x, y)
        shape(rrect(-140, -150, 280, 300, 26), "#ffffff", "#d9cdb8", 8, g)
        if i == 0:
            continue
        text("?", 0, 0, 140, FONT_TITLE, "#d9cdb8", parent=g)
    card = group(None, 240, 200)
    shape(rrect(-140, -150, 280, 300, 26), "#ffe9f0", "#ff2b6e", 8, card)
    MantisFront(card, 0, 110, 0.32)
    key(card, T(0.3), 960, 620, s=2.2, ease="inout"); key(card, T(1.3), 240, 200, s=1.0)
    t = text("1 / 13", 1700, 1000, 60, FONT_SANS, "#a57a52")
    pop(t, 1.4)


def a_twelve():
    bgs.white()
    d = Dog(None, 1450, 860, 0.5, eyes="dot", arms="point")
    t = ui.title(["12 MORE"], None, 600, 480, 170)
    pop(t.root, 0.9)


def a_lore():
    bgs.sand_card()
    text("CRUSTY", 960, 380, 200, FONT_ROUND, "#a57a52")
    text("LORE", 960, 640, 200, FONT_ROUND, "#a57a52")
    with mono("#8c6644"):
        Shrimp(None, 380, 1000, 0.7)
        Lobster(None, 1600, 1060, 0.6)
    cam(T(0), 960, 540, 1.0, ease="lin"); cam(T(3.9), 960, 540, 1.08)


def a_diverse():
    bgs.beach_rocks()
    items = [(CrabSide, dict(x=420, y=1000, s=0.85), 2.8), (Shrimp, dict(x=1000, y=1010, s=0.8), 3.5),
             (Lobster, dict(x=1560, y=1060, s=0.8), 4.3)]
    for cls, kw, t in items:
        o = cls(None, **kw)
        pop(o.root, t, kw["s"])
    rnd = random.Random(4)
    for i in range(8):
        cls = rnd.choice([CrabSide, Shrimp, Isopod])
        o = cls(None, rnd.uniform(150, 1800), rnd.uniform(780, 860), 0.25)
        pop(o.root, 5.1 + i * 0.07, 0.25)


def a_features_intro():
    bgs.white()
    d = Dog(None, 420, 860, 0.5, eyes="dot", arms="chest", flip=True)
    board = group(None, 1250, 520)
    shape(rrect(-450, -380, 900, 760, 30), "#fffdf5", INK, 8, board)
    for k in range(4):
        shape(rrect(-380, -270 + k * 160, 80, 80, 12), "#ffffff", INK, 7, board)
        stroke(line((-260, -230 + k * 160), (330, -230 + k * 160)), "#dddddd", 10, board)
    pop(board, 0.3)


CHECK = [("2 body segments", 1.0), ("jointed legs", 2.1), ("exoskeleton", 2.8), ("special limbs", 8.5)]


def a_checklist():
    bgs.white()
    dg = LobsterDiagram(None, 520, 470, 1.05, red=False)
    red = LobsterDiagram(None, 520, 470, 1.05, red=True)
    show(red.root, T(2.8))
    show(dg.claws, T(99)); show(red.claws, T(8.5))
    board = group(None, 1350, 520)
    shape(rrect(-450, -380, 900, 760, 30), "#fffdf5", INK, 8, board)
    for k, (s, t) in enumerate(CHECK):
        shape(rrect(-380, -270 + k * 160, 80, 80, 12), "#ffffff", INK, 7, board)
        tx = text(s, -260, -230 + k * 160, 54, FONT_HAND, INK, parent=board, align="LEFT")
        ck = stroke(poly([(-370, -235 + k * 160), (-345, -205 + k * 160), (-290, -290 + k * 160)], closed=False),
                    "#3ad15a", 16, board)
        show(tx, T(t)); show(ck, T(t + 0.15))
    for o in (dg.abdomen,):
        pass


def a_limb_grid():
    bgs.white()
    specs = [("claws", 1.6, lambda g: props.limb_claw(g, 160, 0, 0.7)),
             ("clubs", 2.6, lambda g: props.limb_club(g, 150, 30, 0.8)),
             ("hooks", 3.3, lambda g: props.limb_hook(g, 90, 120, 0.8)),
             ("feathery", 4.0, lambda g: props.limb_feather(g, 120, 120, 0.75)),
             ("cannons", 5.6, lambda g: props.limb_cannon(g, 180, 0, 0.75))]
    for i, (name, t, mk) in enumerate(specs):
        x = 220 + i * 370
        g = group(None, x, 480)
        shape(rrect(-170, -260, 340, 520, 30), "#f3f6fb", None, 0, g)
        mk(g)
        text(name, 0, 330, 54, FONT_HAND, INK, parent=g)
        pop(g, t)


def a_later():
    bgs.white()
    d = Dog(None, 960, 860, 0.55, eyes="closed", arms="shrug", mouth="smile")


def cycle_wheel(focus=None, t_focus=0.0):
    bgs.white()
    nodes = [("EGG", 960, 230), ("LARVA", 1380, 560), ("JUVENILE", 960, 890), ("ADULT", 540, 560)]
    for i in range(4):
        a = nodes[i]; b = nodes[(i + 1) % 4]
        mx, my = (a[1] + b[1]) / 2, (a[2] + b[2]) / 2
        cx, cy = 960 + (mx - 960) * 1.45, 560 + (my - 560) * 1.45
        stroke(path(f"M{a[1]},{a[2]} Q{cx},{cy} {b[1]},{b[2]}"), "#cfcfcf", 12)
    groups = []
    for i, (name, x, y) in enumerate(nodes):
        g = group(None, x, y)
        shape(circle(0, 0, 130), "#ffffff", "#cfcfcf", 12, g)
        if i == 0:
            Egg(g, 0, 0, 60)
        elif i == 1:
            Zoea(g, 0, 10, 0.45)
        elif i == 2:
            CrabSide(g, 0, 50, 0.22)
        else:
            CrabSide(g, 0, 70, 0.42)
        text(name, 0, 175, 44, FONT_HAND, INK, parent=g)
        groups.append(g)
    return nodes, groups


def a_cycle():
    nodes, gs = cycle_wheel()
    for i, g in enumerate(gs):
        pop(g, 2.9 + i * 0.25)


def a_stage(idx, title, t_title):
    def fn():
        nodes, gs = cycle_wheel()
        n = nodes[idx]
        cam(T(0), 960, 560, 1.0, ease="inout"); cam(T(0.9), n[1], n[2] + 40, 2.6)
        tt = ui.stage_title(title, None, n[1], n[2] - 200, 60)
        show(tt, T(t_title))
    fn.__name__ = f"a_stage_{idx}"
    return fn


def a_lay_eggs():
    bgs.beach_rocks()
    c = CrabFront(None, 960, 1000, 1.05, eggs=True, claws_up=True, mouth="smile")
    nums = ["100s", "1,000s"]
    for i, n in enumerate(nums):
        t = text(n, 960, 220, 150, FONT_TITLE, "#ffffff", INK, 12)
        show(t, T(1.3 + i * 1.0), T(2.3) if i == 0 else None)


def a_carry():
    bgs.white()
    p = ui.photo("crab_eggs", None, 760, 520, 1050, crop=(0.1, 0.05, 0.95, 0.95))
    lab = ui.label("eggs", 1300, 560, "right", size=56, lead=90)
    stroke(line((1300, 560), (840, 560)), "#ffffff", 5)
    pop(lab, 0.8)


def a_fart():
    bgs.shoreline()
    c = CrabFront(None, 1240, 450, 0.32, mouth="smile")
    for k in range(3):
        cl = fx.water_puddle_cloud(None, 1080 - k * 90, 480 + k * 40, 0.5)
        show(cl, T(0.9 + k * 0.4))
        key(cl, T(0.9 + k * 0.4), s=0.1, ease="out"); key(cl, T(1.6 + k * 0.4), s=0.6 + k * 0.2)
    t = text("pfft", 1000, 330, 90, FONT_HAND, "#8a6a3a")
    pop(t, 0.9)
    cam(T(0), 960, 540, 1.0, ease="lin"); cam(T(3.5), 1150, 470, 1.5)


def a_hatch():
    bgs.deep_blue()
    e = Egg(None, 960, 560, 160)
    for f in range(0, 18, 2):
        key(e.root, T(f / 24), rot=(6 if f % 4 == 0 else -6), ease="const")
    show(e.root, None, T(0.85))
    z = Zoea(None, 960, 560, 1.2)
    show(z.root, T(0.85))
    key(z.root, T(0.85), s=0.4, ease="back"); key(z.root, T(1.2), s=1.2)
    p = fx.particles(None, 960, 560, 14, 230, "#ff9d0a", (8, 16), seed=4)
    show(p, T(0.85), T(1.3))


def a_alien():
    bgs.white()
    ui.photo("zoea", None, 520, 520, 760, crop=(0.05, 0.0, 0.95, 1.0))
    z = Zoea(None, 1420, 520, 1.0)
    bob(z.root, T(0), T(2.9), 12, 1.2)
    text("=", 1000, 520, 140, FONT_SANS, INK)


def a_feeding():
    bgs.deep_blue()
    rnd = random.Random(3)
    z = Zoea(None, 400, 560, 0.8, rot=-20)
    key(z.root, T(0), 300, 600, ease="lin"); key(z.root, T(2.7), 1500, 480)
    for i in range(16):
        x = 450 + i * 70 + rnd.uniform(-20, 20)
        y = 560 + rnd.uniform(-80, 60)
        d = shape(circle(x, y, 9), "#7cf08a")
        show(d, None, T(0.15 + (x - 450) / 1100 * 2.7))


def a_eaten():
    bgs.deep_blue()
    rnd = random.Random(21)
    zs = []
    for i in range(40):
        x, y = rnd.uniform(60, 1860), rnd.uniform(80, 1000)
        z = Zoea(None, x, y, 0.16, rot=rnd.uniform(-50, 50))
        zs.append((z, x))
    f = Fish(None, 2300, 520, 1.3)
    key(f.root, T(0.3), 2300, 520, ease="lin"); key(f.root, T(2.2), -600, 560)
    for z, x in zs:
        if rnd.random() < 0.8:
            show(z.root, None, T(0.3 + (2300 - x) / 2900 * 1.9))
    t = text("most get eaten", 960, 980, 70, FONT_HAND, "#ffffff")
    pop(t, 1.0)


def a_lucky():
    bgs.white()
    z = Zoea(None, 960, 540, 0.9)
    for k in range(4):
        sp = fx.sparkle(None, 960 + math.cos(k * 1.6) * 260, 540 + math.sin(k * 1.6) * 200, 34)
        pop(sp, 0.05 * k)


SHOTS = [
    (0.00, 2.90, a_hello),
    (2.90, 4.85, a_crab_sized),
    (4.85, 6.50, a_wonder),
    (6.50, 9.30, a_crustiest),
    (9.30, 10.70, a_no),
    (10.70, 14.40, a_find_out),
    (14.40, 18.40, a_opponent),
    (18.40, 21.00, a_vs),
    (21.00, 24.40, a_ruler),
    (24.40, 27.00, a_colorful),
    (27.00, 29.20, a_dont_fool),
    (29.20, 34.00, a_weapons),
    (34.00, 36.70, a_burrow_section),
    (36.70, 41.10, a_eyes_indep),
    (41.10, 44.40, a_lock),
    (44.40, 47.70, a_three_ms),
    (47.70, 50.70, a_bullet),
    (50.70, 52.80, a_clubs_label),
    (52.80, 58.90, a_newtons),
    (58.90, 63.80, a_glass),
    (63.80, 65.50, a_dude),
    (65.50, 69.10, a_instakill),
    (69.10, 72.20, a_chance),
    (72.20, 74.30, a_forwards),
    (74.30, 76.50, a_dodge),
    (76.50, 79.30, a_counter),
    (79.30, 82.20, a_part_one),
    (82.20, 86.80, a_vaporize),
    (86.80, 90.00, a_bubble_forms),
    (90.00, 93.30, a_collapse),
    (93.30, 99.90, a_shockwave),
    (99.90, 105.60, a_stunned),
    (105.60, 109.40, a_species),
    (109.40, 112.20, a_bonk),
    (112.20, 116.40, a_collection),
    (116.40, 119.40, a_twelve),
    (119.40, 123.30, a_lore),
    (123.30, 129.00, a_diverse),
    (129.00, 131.40, a_features_intro),
    (131.40, 140.90, a_checklist),
    (140.90, 147.30, a_limb_grid),
    (147.30, 149.00, a_later),
    (149.00, 153.90, a_cycle),
    (153.90, 155.90, a_stage(0, "1) EGG STAGE", 0.9)),
    (155.90, 159.60, a_lay_eggs),
    (159.60, 162.50, a_carry),
    (162.50, 166.00, a_fart),
    (166.00, 168.40, a_stage(1, "2) LARVAL STAGE", 1.0)),
    (168.40, 170.80, a_hatch),
    (170.80, 173.70, a_alien),
    (173.70, 176.40, a_feeding),
    (176.40, 179.20, a_eaten),
    (179.20, 180.10, a_lucky),
]
