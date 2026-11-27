"""Shot-for-shot recreation of the reference video, 0:00 - 3:00.

Every function builds one shot.  Times inside a shot are shot-local seconds (T(t) -> absolute frame).
SHOTS (bottom) lists (start, end, fn) in absolute seconds; cut points come from scene detection on the
reference and the 4 fps frame study (see docs/STYLE_GUIDE.md).
"""
from doggo.core import *
from doggo.chars import Dog, Stickman
from doggo.creatures import (MantisFront, MantisSide, MantisTop, MantisEyesBig, MantisFaceClose, ClubArm, ClubFolded,
                             M_RED, M_RED_L)
from doggo.sealife import (CrabSide, CrabFront, Lobster, Shrimp, Isopod, LobsterDiagram, Zoea, Egg, Fish, Manta,
                           SpiderCrabSilhouette)
from doggo import bgs, props, fx, ui

GRAY_DOG = dict(color="#8d949c", ink="#141b26", collar="#8e1a20")
DOG_X, DOG_Y, DOG_S = 1360, 805, 0.5      # the standard 'dog on white' placement


def std_dog(x=DOG_X, y=DOG_Y, s=DOG_S, **kw):
    bgs.white()
    return Dog(x=x, y=y, s=s, **kw)


def dog_line(parent, hand, tip, sag=60):
    """a thin fishing line from hand to tip (quadratic sag)"""
    mx, my = (hand[0] + tip[0]) / 2, min(hand[1], tip[1]) - sag
    return stroke(path(f"M{hand[0]},{hand[1]} Q{mx},{my} {tip[0]},{tip[1]}"), "#222222", 3, parent)


# ================================================================= 0:00 intro
def s_boat():
    bgs.sea_surface(horizon=240)
    crew = group()
    st = Stickman(crew, 1090, 520, 0.42, eyes="dot", mouth="smile", arms="down")
    d = Dog(crew, 1350, 520, 0.22, arms="chest", eyes="closed")
    d.set(1.3, arms="up", eyes="dot")
    sp = fx.sparkle(None, 1350 + (130 - 385) * 0.22, 520 + (290 - 945) * 0.22, 26)
    show(sp, T(1.3))
    rod = props.fishing_rod(None, 1500, 500, 1.0, rot=-48, length=480)
    stroke(line((1500 + 480 * math.cos(math.radians(-48)), 500 + 480 * math.sin(math.radians(-48))), (1830, 520)), "#333333", 3)
    props.net_basket(None, 1830, 520, 0.22)
    boat = props.boat_side(None, 860, 660, 1.75)
    for o in (boat, crew):
        key(o, T(0), rot=0, ease="inout"); key(o, T(1.2), rot=-0.8, ease="inout"); key(o, T(2.46), rot=0.3)


def s_deck():
    shape(rect(-100, -100, 2120, 1300), "#ffffff")
    shape(rect(-100, 200, 2120, 60), "#7fbaf3")
    stroke(line((-100, 262), (2020, 262)), "#111111", 8)
    stroke(line((-100, 300), (2020, 300)), "#c8c8c8", 8)
    shape(smooth([(-100, 690), (900, 650), (2020, 560), (2020, 1300), (-100, 1300)], t=0.3), "#a67c52")
    for k in range(8):
        stroke(line((-100, 730 + k * 52), (2020, 660 + k * 58)), "#8e6438", 5)
    props.sword(None, 570, 940, 0.55, rot=-20)
    props.shield_flat(None, 860, 935, 0.7)
    st = Stickman(None, 730, 925, 0.55, eyes="smug", mouth="flat")
    d = Dog(None, 1060, 905, 0.76, legs="wide", brows="smug", eyes="angry")
    d.set(1.55, eyes="wide", brows="none")
    key(d.head, T(0), rot=-6)


def s_bow():
    """deck top view from the bow; starts zoomed on the scared stickman, pulls out to reveal the crowd"""
    bgs.solid("#86bdf7")
    shape(rect(-400, 300, 2720, 1400), "#a67c52")
    for i in range(-6, 7):
        stroke(line((960 + i * 40, 150), (960 + i * 300, 1500)), "#8e6438", 12)
    # hull rim (white V bow)
    shape(poly([(-400, 420), (960, -40), (2320, 420), (2320, 240), (960, -260), (-400, 240)]), "#f4f6f6", "#c9c9c9", 6)
    shape(poly([(-400, 420), (-60, 1500), (-400, 1500)]), "#f4f6f6", "#c9c9c9", 6)
    shape(poly([(2320, 420), (1980, 1500), (2320, 1500)]), "#f4f6f6", "#c9c9c9", 6)
    # crowd
    MantisFront(None, 620, 560, 0.28)
    CrabSide(None, 1180, 520, 0.42, col="#f08a1a")
    Lobster(None, 1500, 820, 0.35)
    Shrimp(None, 430, 820, 0.38, flip=True)
    Isopod(None, 520, 1050, 0.4)
    CrabSide(None, 1080, 1080, 0.36, col="#9aa64a", dark="#7a8635")
    glow = group()
    fx.glow(glow, 800, 690, 70, "#7ff3ff", 0.9)
    shape(circle(800, 690, 16), "#e9ffff", parent=glow)
    show(glow, T(2.9))
    # stickman & gear (centre)
    gear = group()
    props.sword(gear, 860, 760, 0.18, rot=-25)
    props.shield_flat(gear, 960, 760, 0.2)
    st = Stickman(gear, 910, 760, 0.25, eyes="worried", mouth="wobble", arms="scared", legs="crouch")
    st.set(2.0, eyes="tiny", mouth="flat", arms="down", legs="stand")
    # giant spider-crab legs reaching in (top right) at 9.0s
    legs = group(None, 2300, -200)
    for k in range(3):
        pts = [(0, k * 90), (-330 - k * 60, 140 + k * 110), (-480 - k * 80, 420 + k * 90)]
        stroke(poly(pts, closed=False), "#111111", 70, legs)
        stroke(poly(pts, closed=False), "#e8463a", 50, legs)
        for j in range(4):
            px = pts[1][0] + (pts[2][0] - pts[1][0]) * j / 4
            py = pts[1][1] + (pts[2][1] - pts[1][1]) * j / 4
            stroke(line((px, py), (px + 30, py - 22)), "#111111", 8, legs)
    key(legs, T(0), 2700, -400); key(legs, T(4.05), 2700, -400, ease="out"); key(legs, T(4.45), 2120, -80)
    wobble(legs, T(4.5), T(5.7), 6, 3)
    # camera: close on stickman, then pull back
    cam(T(0), 910, 700, 4.3, ease="lin"); cam(T(1.7), 915, 705, 4.45, ease="cin"); cam(T(2.1), 960, 540, 1.0)


def s_lift():
    bgs.white()
    d = Dog(None, 1180, 1880, 1.95, eyes="wide", brows="none", arms="lift", mouth="smile")
    hx, hy = 1180 + (-40 - 385) * 1.95, 1880 + (120 - 945) * 1.95
    st = Stickman(None, hx + 10, hy + 175, 0.36, eyes="squint", mouth="flat", arms="up", legs="stand")
    d.set(0.27, eyes="dot", brows="raised")


def s_aquarium_throw():
    bgs.white()
    props.aquarium(None, 400, 300, 1.28)
    d = Dog(None, 1330, 830, 0.43, arms="up", eyes="dot")
    hand = (1330 + (130 - 385) * 0.43, 830 + (290 - 945) * 0.43)
    sw = switch("a")
    tips = {"a": (hand[0] - 120, hand[1] - 60), "b": (hand[0] - 350, hand[1] - 180), "c": (780, 220), "d": (720, 330)}
    for k, tip in tips.items():
        g = group()
        dog_line(g, hand, tip, 40 if k != "c" else 160)
        Stickman(g, tip[0], tip[1] + 95, 0.24, eyes="wide", mouth="o", arms="up", legs="float")
        sw.add(k, g)
    sw.at(T(0.1), "a"); sw.at(T(0.35), "b"); sw.at(T(0.6), "c"); sw.at(T(1.05), "d")
    gone = group()
    sw.add("none", gone)
    sw.at(T(1.3), "none")
    sp = props.splash(None, 720, 420, 0.25)
    show(sp, T(1.3))
    d.set(1.3, arms="chest", eyes="closed")


def s_sink():
    bgs.ruins_underwater()
    st = Stickman(None, 1000, 300, 0.55, eyes="wide", mouth="o", arms="flail", legs="float")
    key(st.root, T(0), 940, 230, rot=-35, ease="lin"); key(st.root, T(1.17), 1060, 420, rot=-25)
    fx.bubbles_rising(None, 980, 150, 3)


def s_chain():
    bgs.sea_surface(horizon=440)
    ch = props.chain(None, 960, -120, 980)
    key(ch, T(0), 960, -60, ease="lin"); key(ch, T(3.5), 960, -160)
    sp = props.splash(None, 960, 700, 2.6)
    show(sp, T(3.53))


def s_challenger():
    bgs.sea_surface(horizon=430)
    rig = group(None, 0, 0)
    props.chain(rig, 960, -400, 300)
    props.net_basket(rig, 960, -150, 1.9)
    m = MantisFront(rig, 990, 975, 1.15)
    key(rig, T(0), 0, 40, ease="out"); key(rig, T(1.0), 0, 0)
    for i, (dx, dy) in enumerate(((-300, 880), (260, 900), (-120, 930), (380, 860))):
        dr = shape(ellipse(960 + dx, dy, 6, 12), "#ffffff", None, 0)
        key(dr, T(0), 960 + dx, dy, ease="in"); key(dr, T(0.8), 960 + dx, dy + 200)
    t = ui.title(["CHALLENGER 1", "MANTIS SHRIMP"], None, 960, 135, 170, 150)
    show(t.lines[0], T(0.77)); show(t.lines[1], T(1.77))
    key(m.eyes[0], T(0), rot=0); key(m.eyes[1], T(0), rot=0)


def s_hand_hold():
    bgs.white()
    d = Dog(None, 1320, 1950, 2.05, eyes="dot", brows="soft", mouth="smile", arms="none")
    props.big_hand(None, 640, 880, 1.15)
    m = MantisFront(None, 560, 850, 0.68)
    d.set(0.15, eyes="closed")
    d.set(1.92, eyes="dot")
    d.set(2.76, brows="raised")
    lab = group()
    text('7"', 560, 345, 62, FONT_SANS, "#111111", parent=lab)
    text("~18cm", 560, 400, 26, FONT_SANS_SEMI, "#bdbdbd", parent=lab)
    show(lab, T(1.92))


def s_photo_peacock():
    bgs.white()
    c = ui.photo_card("mantis_peacock", "PEACOCK MANTIS SHRIMP", "Odontodactylus scyllarus", None, 960, 450, 1150)
    key(c, T(0), s=1.0, ease="lin"); key(c, T(3.08), s=1.03)


def s_aquarium_toss():
    bgs.white()
    props.aquarium(None, 400, 300, 1.28)
    d = Dog(None, 1330, 830, 0.43, arms="hold", eyes="dot", brows="smug")
    hand = (1330 + (100 - 385) * 0.43, 830 + (580 - 945) * 0.43)
    held = MantisFront(None, hand[0] - 10, hand[1] + 10, 0.12)
    show(held.root, None, T(1.56))
    sw = switch("none")
    sw.add("none", group())
    for k, tip in {"b": (hand[0] - 200, hand[1] - 250), "c": (900, 200), "d": (820, 330)}.items():
        g = group()
        dog_line(g, (hand[0] + 30, hand[1] - 330), tip, 80)
        MantisFront(g, tip[0], tip[1] + 60, 0.12)
        sw.add(k, g)
    sw.at(T(1.56), "b"); sw.at(T(1.85), "c"); sw.at(T(2.1), "d"); sw.at(T(2.4), "none")
    d.set(1.56, arms="up")
    d.set(2.4, arms="chest", eyes="closed", brows="soft")
    sp = props.splash(None, 820, 420, 0.22)
    show(sp, T(2.4))


def big_stick_head(parent=None, x=-60, y=1010, r=470, face="u"):
    g = group(parent, x, y)
    shape(circle(0, 0, r), "#ffffff", "#111111", 14, g)
    if face == "u":
        shape(circle(395, -245, 16), "#111111", None, 0, g)
        stroke(smooth([(150, -40), (165, -20), (180, -40)], closed=False), "#111111", 9, g)
        stroke(smooth([(220, 20), (235, 40), (250, 20)], closed=False), "#111111", 9, g)
    elif face == "nervous":
        shape(circle(395, -245, 26), "#ffffff", "#111111", 8, g)
        shape(circle(400, -243, 8), "#111111", None, 0, g)
        stroke(smooth([(150, -40), (175, -30), (200, -45), (225, -30), (250, -40)], closed=False), "#111111", 8, g)
        shape(smooth([(330, -330), (345, -300), (330, -290), (318, -300)]), "#8fd3ff", "#111111", 4, g)
    stroke(line((r - 40, -40), (r + 10, -70)), "#111111", 12, g)
    return g


def s_landing():
    bgs.ruins_underwater()
    m = MantisFront(None, 1660, 1010, 0.74)
    key(m.root, T(0), 1700, 120, rot=40, ease="in"); key(m.root, T(0.55), 1660, 1010, rot=0, ease="out")
    key(m.root, T(0.65), 1660, 990, ease="in"); key(m.root, T(0.75), 1660, 1010)
    big_stick_head()


def s_face_close():
    bgs.ruins_underwater(None, -1500, -1450, 2.6)
    f = MantisFaceClose(None, 900, 640, 1.05)
    key(f.root, T(0), s=1.0, ease="lin"); key(f.root, T(1.67), s=1.06)


def s_photo_burrow():
    bgs.white()
    ui.photo("mantis_burrow", None, 640, 520, 860, crop=(0.1, 0.0, 0.9, 1.0))
    d = Dog(None, 1480, 900, 0.44, eyes="side", arms="chest")


def s_eyes(rot_plan):
    def fn():
        bgs.ruins_underwater(None, -960, -1940, 3.2)
        e = MantisEyesBig(None, 960, 1140, 1.0)
        for t, l, r in rot_plan:
            key(e.eyeL, T(t), rot=l, ease="const")
            key(e.eyeR, T(t), rot=r, ease="const")
    return fn


s_eyes_a = s_eyes([(0, 0, 0), (0.71, -35, 0), (1.21, -35, 35), (1.71, 20, 35), (1.95, 0, 0)])
s_eyes_a.__name__ = "s_eyes_a"
s_eyes_b = s_eyes([(0, 25, -25), (0.46, 0, 0), (0.96, -15, 15)])
s_eyes_b.__name__ = "s_eyes_b"


def burrow_scene(dog_x=1480, dog_y=1300, mantis=True, mx=480, my=1010, ms=1.0):
    bgs.burrow_dark()
    d = Dog(None, dog_x, dog_y, 1.15, arms="none", **GRAY_DOG)
    shape(smooth([(1000, 1100), (1100, 900), (1500, 860), (2020, 880), (2020, 1200)]), "#f6dcc0")
    shape(smooth([(-100, 1100), (-100, 930), (300, 900), (800, 960), (1100, 1100)]), "#f6dcc0")
    m = MantisSide(None, mx, my, ms) if mantis else None
    return d, m


def s_vision_dog():
    d, _ = burrow_scene(980, 1130, mantis=False)
    blur_below(16)
    with layer("fg"):
        br = fx.brackets(None, 960, 470, 1000, 760, "#ffffff", 9, 90)
        key(br, T(0), s=1.12, ease="out"); key(br, T(1.5), s=1.0)
        show(br, None, T(2.0))
        tb = fx.target_box(None, 960, 470, 970, 540, "#46f01c", "TARGET LOCKED", 9)
        show(tb, T(2.0))
        ui.caption("MANTIS VISION", None, 990, 66, "#ffffff", 0.85)
    cam(T(0), 960, 540, 1.0, ease="lin"); cam(T(3.79), 960, 520, 1.04)


def s_mantis_enters():
    d, m = burrow_scene()
    key(m.root, T(0), -500, 1010, ease="lin"); key(m.root, T(1.2), 470, 1010, ease="out"); key(m.root, T(1.5), 480, 1010)
    m.legs and wobble(m.legs, T(0), T(1.2), 4, 2)


def s_rear():
    bgs.burrow_dark()
    m = MantisSide(None, 520, 1250, 1.9)
    key(m.root, T(0), rot=-16)
    cam(T(0), 960, 540, 1.0)


def s_speed_clubs():
    bgs.solid("#2b44b6")
    blur_below(22)
    f = MantisFaceClose(None, 820, 900, 1.2)
    set_alpha(f.root, 0.55)
    with layer("fg"):
        fx.speed_lines_anim(T(0), T(3.51), None, 2, cx=960, cy=560, r0=430, n=30)
        clubs = group(None, 960, 590)
        shape(rrect(-260, -40, 520, 80, 30), M_RED_L, "#111111", 10, clubs)
        shape(rect(-40, -44, 40, 88), M_RED, None, 0, clubs)
        for cx in (-440, 440):
            shape(circle(cx, 0, 350), "#f0123f", "#111111", 14, clubs)
            shape(circle(cx - 60, -40, 280), "#f4214d", None, 0, clubs)
        key(clubs, T(0), s=0.55, ease="out"); key(clubs, T(0.3), s=1.0)
        wobble(clubs, T(0.3), T(3.5), 6, 2)


def s_photo_club():
    bgs.white()
    p = ui.photo("mantis_peacock", None, 880, 520, 560, crop=(0.33, 0.12, 0.72, 0.95))
    lab = group()
    text("club", 830, 900, 30, FONT_SANS, "#ffffff", parent=lab)
    stroke(smooth([(790, 890), (760, 860), (770, 820)], closed=False), "#ffffff", 4, lab)
    show(lab, T(0.8))


def s_force():
    d = std_dog()
    t = text("~1500N", 470, 490, 150, FONT_SANS, "#111111")
    show(t, T(1.57))
    d.set(1.57, eyes="wide", brows="none")
    d.set(2.32, arms="shrug", eyes="dot", brows="raised")


def s_glass_crack():
    d, m = burrow_scene()
    arm = ClubArm(None, 760, 790, 300, rot=180)
    show(arm.root, T(1.64), T(2.1))
    key(arm.root, T(1.64), sx=0.2, s=1.0, ease="out"); key(arm.root, T(1.8), s=1.0)
    ring = fx.impact_ring(None, 1180, 620, 230, "#ffffff", 12)
    show(ring, T(1.72), T(2.4))
    d.set(1.64, eyes="wide", mouth="smile")
    cr = props.cracks(None, 1330, 560, 1.9, "#1b2230", seed=5, r=330, w=10)
    cr2 = props.cracks(None, 1330, 560, 1.9, "#d9dee6", seed=5, r=330, w=5)
    show(cr, T(4.9)); show(cr2, T(4.9))
    shake(T(1.7), T(2.3), 18)


def s_leak():
    bgs.white()
    props.aquarium(None, 400, 300, 1.28, cracked=True, leaking=True)
    MantisFront(None, 870, 600, 0.1)
    d = Dog(None, 1290, 830, 0.43, eyes="dot", brows="worried", mouth="flat", arms="chest")
    d.set(0.75, arms="shrug", brows="angry", mouth="open", eyes="angry")
    d.set(2.3, arms="chest", mouth="frown")


def s_vision_flash():
    bgs.ruins_underwater(None, -1700, -1500, 2.6)
    fx.brackets(None, 960, 540, 1000, 600, "#ffffff", 9, 90)
    ui.caption("MANTIS VISION", None, 990, 66, "#ffffff", 0.85)


def s_vision_stick():
    bgs.ruins_underwater(None, -1100, -1150, 2.25)
    st = Stickman(None, 930, 960, 1.05, eyes="wide", mouth="flat", arms="fight", legs="stand")
    props.sword(st.root, 80, -170, 1.0, rot=125)
    props.shield(st.root, 85, -150, 0.85)
    shape(smooth([(990, 770), (1005, 795), (990, 805), (978, 795)]), "#8fd3ff", "#111111", 3)
    br = fx.brackets(None, 960, 760, 860, 520, "#ffffff", 9, 70)
    show(br, None, T(0.35))
    tb = fx.target_box(None, 960, 760, 860, 480, "#46f01c", "TARGET LOCKED", 8)
    show(tb, T(0.35))
    ui.caption("MANTIS VISION", None, 1000, 66, "#ffffff", 0.85)


def s_ghost():
    bgs.ruins_underwater()
    gd = Dog(None, 960, 1500, 1.45, arms="none", eyes="dot", color="#b9d3ee", ink="#5f86b8", collar="#7c9fcc")
    set_alpha(gd.root, 0.55)
    m = MantisFront(None, 1450, 990, 0.62)
    big_stick_head(face="nervous")
    wobble(m.root, T(0), T(3.3), 2, 6)


def s_cone():
    bgs.sand_topdown()
    st = group(None, 520, 400)
    props.shield(st, 25, -45, 0.35)
    shape(circle(0, 0, 42), "#ffffff", "#111111", 7, st)
    props.sword(st, 10, 40, 0.38, rot=20)
    m = MantisTop(None, 1250, 420, 1.15)
    cone = fx.gradient_cone(None, 990, 420, 800, 260)
    key(cone, T(0.0), sx=0.0, sy=0.3, ease="out"); key(cone, T(0.55), sx=0.0, sy=0.3, ease="out"); key(cone, T(0.95), s=1.0)


def s_dodge_wait():
    bgs.ruins_underwater()
    m = MantisFront(None, 1120, 900, 0.62)
    st = Stickman(None, 480, 1000, 0.95, eyes="side", mouth="flat", arms="fight", legs="stand", flip=False)
    props.shield(st.root, -70, -150, 0.8)
    sw = props.sword(st.root, 80, -170, 1.0, rot=-5)
    key(sw, T(0), x=80, ease="const"); key(sw, T(1.05), x=140, ease="const"); key(sw, T(1.3), x=80)


def s_counter():
    bgs.ruins_underwater()
    shape(rect(-100, -100, 2120, 700), Grad([(0, "#9fd0fb"), (1, "#5aa8f5", 0.0)], (0, 0), (0, 700)))
    for k in range(9):
        stroke(smooth([(-100, 60 + k * 70), (500, 40 + k * 70), (1100, 70 + k * 70), (2020, 50 + k * 70)], closed=False),
               "#d6ecff", 10, alpha=0.6)
    m = MantisFront(None, 900, 960, 0.62)
    arm = ClubArm(None, 830, 760, 520, thick=55, club_r=70)
    st = Stickman(None, 1300, 1000, 0.85, eyes="squint", mouth="grit", arms="fight", legs="wide", flip=True)
    props.shield(st.root, -75, -150, 0.75)
    sw = props.sword(st.root, 80, -170, 0.9, rot=0)
    for k in range(6):
        key(sw, T(0.25 + k * 0.5), x=80, ease="const"); key(sw, T(0.5 + k * 0.5), x=150, ease="const")
    ui_g = group(None, 470, 1000)
    shape(rrect(-120, -24, 240, 48, 24), "#ffffff", None, 0, ui_g, alpha=0.35)
    text("Dodge Roll", -20, 0, 24, FONT_SANS_SEMI, "#ffffff", parent=ui_g, alpha=0.9)
    shape(circle(80, 0, 16), "#ffffff", None, 0, ui_g, alpha=0.8)


def s_part_one():
    d = std_dog(x=1240)
    d.set(0.6, eyes="wide", brows="none")
    d.set(1.4, eyes="dot", brows="soft", arms="hip")


def s_slow_strike():
    bgs.ruins_underwater(None, -900, -1000, 2.1)
    m = MantisSide(None, 1500, 1350, 1.25, clubs=False)
    key(m.root, T(0), rot=-25)
    arm = ClubArm(None, 1560, 700, 900, s=1.0, thick=70, club_r=95, rot=8, glow=True)
    key(arm.root, T(0), sx=0.35, sy=1.0, ease="const"); key(arm.root, T(0.85), sx=0.35, sy=1.0, ease="out")
    key(arm.root, T(1.3), sx=1.0, sy=1.0)
    pts = fx.particles(None, 760, 520, 22, 220, "#ffbf1a", (6, 10))
    show(pts, T(1.2))
    key(pts, T(1.2), 760, 520, ease="lin"); key(pts, T(4.4), 720, 500)


def s_bubble():
    bgs.ruins_underwater(None, -1500, -1650, 2.4)
    blur_below(7)
    with layer("fg"):
        arm = ClubArm(None, 2500, 520, 900, thick=110, club_r=170, glow=True)
        pts = fx.particles(None, 940, 560, 26, 260, "#ffbf1a", (7, 12))
        key(pts, T(0), s=1.0, ease="in"); key(pts, T(0.45), s=0.15)
        show(pts, None, T(0.55))
        b = fx.bubble(None, 940, 590, 235)
        show(b, T(0.55), T(6.8))
        key(b, T(0.55), s=0.05, ease="out"); key(b, T(1.1), s=1.0)
        key(b, T(5.7), s=1.0, ease="in"); key(b, T(6.4), s=0.05)
        for k in range(18):
            fl = fx.bubble(None, 940, 590, 235, seed=10 + k)
            show(fl, T(1.4 + k * 0.25), T(1.65 + k * 0.25))
        cap = ui.caption("CAVITATION BUBBLE", None, 1010, 62, "#ffffff", 0.9, x=900)
        show(cap, T(2.16), T(5.7))
        ex = fx.starburst(None, 930, 600, 1.0)
        show(ex, T(6.6))
        key(ex, T(6.6), s=0.25, ease="out"); key(ex, T(7.1), s=1.25)
    shake(T(6.7), T(7.42), 22)


def s_shockwave():
    bgs.ruins_underwater()
    blur_below(14)
    with layer("fg"):
        st = Stickman(None, 1500, 1010, 0.85, eyes="squint", mouth="grit", arms="fight", legs="wide", flip=True)
        props.shield(st.root, -75, -150, 0.75)
        m = MantisFront(None, 1060, 960, 0.62)
        arm = ClubArm(None, 990, 780, 600, thick=55, club_r=65)
        for k in range(10):
            ex = fx.starburst(None, 330, 800, 0.5, seed=30 + k)
            show(ex, T(k * 0.33), T(k * 0.33 + 0.33))
        sw = fx.swoosh(None, 1100, 820, 900, 90, "#ffffff", 9)
        show(sw, T(3.25))
        st.set(3.25, eyes="spiral", mouth="open", arms="flail", legs="float")
        key(st.root, T(3.25), 1500, 1010, rot=0, ease="out"); key(st.root, T(4.3), 1640, 900, rot=40)


def s_float_far():
    shape(rect(-100, -100, 2120, 1300), Grad([(0, "#8cc4fb"), (1, "#2d8ef0")], (0, 0), (0, 1080)))
    bgs.kelp_clump(None, 1750, 1150, 7, 400, (250, 420), seed=31)
    shape(smooth([(1350, 1100), (1600, 980), (1800, 900), (2020, 880), (2020, 1200)]), "#f2dfc4", "#d9bf9c", 5)
    bgs.branch_coral(None, 1450, 1080, 0.8)
    st = Stickman(None, 1300, 220, 0.3, eyes="spiral", mouth="open", arms="flail", legs="float")
    for k in range(9):
        key(st.root, T(k * 0.25), rot=k * 90, ease="const")
    MantisEyesBig(None, 420, 1350, 0.7)


def s_float_near():
    shape(rect(-100, -100, 2120, 1300), Grad([(0, "#8cc4fb"), (1, "#2d8ef0")], (0, 0), (0, 1080)))
    bgs.kelp_clump(None, 120, 1150, 6, 300, (200, 330), seed=33)
    st = Stickman(None, 1560, 620, 0.85, eyes="spiral", mouth="open", arms="flail", legs="float")
    key(st.root, T(0), rot=20)
    bob(st.root, T(0), T(4.8), 14, 1.6)
    fx.bubbles_rising(None, 1600, 120, 4, seed=4)
    e = MantisEyesBig(None, 380, 1380, 0.75)
    key(e.root, T(0), 380, 1700, ease="out"); key(e.root, T(1.3), 380, 1380)
    arm = ClubArm(None, 300, 1300, 1100, thick=90, club_r=90, rot=-135)
    show(arm.root, T(4.84), T(5.25))
    st.set(4.84, eyes="dead", mouth="scream", arms="up")
    key(st.root, T(4.84), 1560, 620, rot=20, ease="out"); key(st.root, T(5.5), 1640, 380, rot=60)


def s_club_spear():
    bgs.white()
    c = props.club_icon(None, 560, 470, 1.4)
    s = props.spear_claw_icon(None, 1380, 470, 1.4)
    text("CLUB", 560, 840, 96, FONT_SANS, "#111111")
    t2 = text("SPEAR", 1350, 840, 96, FONT_SANS, "#111111")
    for o in (c, s):
        key(o, T(0), s=1.25, ease="back"); key(o, T(0.3), s=1.4)


def s_stabby():
    bgs.white()
    st = Stickman(None, 740, 800, 0.95, eyes="angry", mouth="grit", arms="down", legs="wide")
    d = Dog(None, 1360, 800, 0.42, eyes="dot", mouth="smile", arms="chest")
    spear = props.limb_spear(None, 1290, 560, 1.0, length=420)
    show(spear, None, T(1.4))
    for k in range(6):
        key(spear, T(k * 0.23), x=1290, ease="const"); key(spear, T(k * 0.23 + 0.11), x=1360, ease="const")
    club = props.limb_club(None, 1310, 560, 0.75, rot=40)
    show(club, T(1.56))
    key(club, T(1.56), rot=60, ease="out"); key(club, T(1.75), rot=28)
    st.set(1.75, eyes="closed", mouth="wobble")


def s_silhouettes():
    bgs.white()
    with mono("#000000"):
        SpiderCrabSilhouette(None, 960, 760, 1.0)
        Lobster(None, 640, 470, 0.38)
        CrabSide(None, 1300, 400, 0.4)
        Isopod(None, 1280, 560, 0.35)
        Shrimp(None, 820, 610, 0.25)
        Lobster(None, 980, 520, 0.55)
        for (x, y, s) in ((540, 330, 0.12), (760, 300, 0.1), (1150, 290, 0.1), (1100, 600, 0.12), (900, 650, 0.1)):
            CrabSide(None, x, y, s)
    m = MantisTop(None, 690, 640, 0.18, rot=-70)
    show(m.root, T(2.1))
    fl = shape(poly([(1400, -100), (2100, -100), (2100, 300), (700, 1200), (300, 1200)]), "#ffee00", alpha=0.9)
    show(fl, T(2.45), T(2.95))
    cam(T(0), 960, 540, 1.0, ease="lin"); cam(T(1.82), 960, 520, 1.12, ease="const"); cam(T(1.83), 900, 470, 2.2, ease="lin")
    cam(T(4.17), 900, 470, 2.3)


def s_dog_talk(arms_seq=(), eyes_seq=(), x=DOG_X):
    def fn():
        d = std_dog(x=x)
        for t, a in arms_seq:
            d.set(t, arms=a)
        for t, e in eyes_seq:
            d.set(t, eyes=e)
    return fn


def s_lore():
    bgs.sand_card()
    text("CRUSTACEAN", 960, 360, 190, FONT_ROUND, "#a57a52")
    text("LORE", 960, 620, 190, FONT_ROUND, "#a57a52")
    with mono("#8c6644"):
        Lobster(None, 360, 1000, 0.55)
        CrabSide(None, 1560, 900, 0.75)


def s_crab_hat():
    bgs.white()
    d = Dog(None, 960, 1760, 1.75, eyes="closed", mouth="smile", arms="chest", brows="none")
    CrabSide(None, 960, 1760 + (180 - 945) * 1.75, 1.0)


def s_lineup():
    bgs.white()
    items = [(CrabSide, dict(x=520, y=1000, s=1.0), 0.85), (Shrimp, dict(x=1520, y=1010, s=1.0), 1.35),
             (Lobster, dict(x=1130, y=1080, s=1.0), 2.1), (Isopod, dict(x=420, y=650, s=0.9), 3.1),
             (CrabFront, dict(x=1560, y=620, s=0.6, col="#ff5a3a", dark="#e03a20"), 3.1)]
    for cls, kw, t in items:
        o = cls(None, **kw)
        show(o.root, T(t))
        key(o.root, T(t), s=kw["s"] * 0.85, ease="back"); key(o.root, T(t + 0.2), s=kw["s"])


def s_diagram():
    bgs.white()
    pale = LobsterDiagram(None, 960, 520, 1.25, red=False)
    red = LobsterDiagram(None, 960, 520, 1.25, red=True)
    show(pale.root, None, T(4.25))
    show(red.root, T(4.25))
    show(pale.abdomen, T(0.5)); show(pale.legs, T(1.75)); show(pale.claws, T(99))
    show(red.claws, T(7.75))
    l1 = ui.label("cephalothorax", 1480, 400, "right", size=42)
    l2 = ui.label("abdomen", 1480, 780, "right", size=42)
    l3 = ui.label("jointed legs", 460, 600, "left", size=42)
    l4 = ui.label("exoskeleton", 1480, 600, "right", size=42)
    show(l2, T(0.5)); show(l3, T(1.5)); show(l4, T(4.25))


def s_limbs():
    d = std_dog(x=1340)
    hand = (1340 + (243 - 385) * 0.5, 805 + (540 - 945) * 0.5)
    seq = [("claw", 0.36, 1.1), ("club", 1.11, 1.86), ("hook", 1.86, 2.6), ("feather", 3.6, 4.35), ("cannon", 5.1, 7.86)]
    makers = {"claw": lambda: props.limb_claw(None, hand[0] + 10, hand[1], 0.75, rot=15),
              "club": lambda: props.limb_club(None, hand[0] + 10, hand[1], 0.8, rot=-10),
              "hook": lambda: props.limb_hook(None, hand[0] + 10, hand[1], 0.9, rot=-5),
              "feather": lambda: props.limb_feather(None, hand[0] + 10, hand[1], 0.9, rot=-10),
              "cannon": lambda: props.limb_cannon(None, hand[0] + 10, hand[1], 0.85)}
    for k, a, b in seq:
        o = makers[k]()
        show(o, T(a), T(b))
        if k == "cannon":
            key(o, T(a), s=0.85, ease="lin"); key(o, T(7.0), s=0.85, ease="in"); key(o, T(7.6), s=1.0)
    d.set(4.36, eyes="wide", brows="none")
    d.set(5.1, eyes="dot", brows="soft")


def lifecycle_row(stage, t_photos=None, t_toon=(), title=None, t_title=None):
    bgs.white()
    row, centres = ui.stage_circles(None, 280, 600, 190, 455)
    keys = ["crab_eggs", "zoea", "crab_adult", "crab_adult"]
    crops = [(0.3, 0.3, 0.7, 0.7), (0.2, 0.1, 0.8, 0.9), (0.2, 0.1, 0.8, 0.9), (0.1, 0.0, 0.9, 1.0)]
    for i, c in enumerate(centres):
        with clipping(("circle", c[0], c[1], 178)):
            g = group()
            ui.photo(keys[i], g, c[0], c[1], 420, crop=crops[i], blur=14)
            shape(circle(c[0], c[1], 200), "#0a1a33", None, 0, g, alpha=0.35)
        if t_photos is not None:
            show(g, T(t_photos + i * 0.25))
    toons = []
    for i, c in enumerate(centres[:2]):
        tg = group()
        with clipping(("circle", c[0], c[1], 178)):
            if i == 0:
                shape(rect(c[0] - 200, c[1] - 200, 400, 210), "#6fb2f5", None, 0, tg)
                shape(rect(c[0] - 200, c[1] + 10, 400, 200), "#f6d3ae", None, 0, tg)
                Egg(tg, c[0], c[1] + 5, 80)
            else:
                shape(rect(c[0] - 200, c[1] - 200, 400, 400), "#2f86ee", None, 0, tg)
                Zoea(tg, c[0] - 10, c[1] + 10, 0.85)
        toons.append(tg)
    for c in centres:
        shape(circle(c[0], c[1], 190), None, "#cfcfcf", 18)
    for i, tg in enumerate(toons):
        if i < len(t_toon):
            show(tg, T(t_toon[i]))
        else:
            show(tg, T(999))
    if title:
        tt = ui.stage_title(title, None, 960, 250, 150)
        show(tt, T(t_title))


def s_cycle_egg():
    lifecycle_row(1, t_photos=3.5, t_toon=(5.0,), title="1) EGG STAGE", t_title=5.75)


def s_cycle_larva():
    lifecycle_row(2, t_photos=0.0, t_toon=(0.0, 0.21), title="2) LARVAL STAGE", t_title=0.96)


def s_berried():
    bgs.beach_rocks()
    low = CrabFront(None, 600, 1000, 0.75, eggs=False, mouth="smile", lash=True)
    up = CrabFront(None, 600, 1000, 1.0, eggs=True, claws_up=True, mouth="o", lash=True)
    show(low.root, None, T(1.55)); show(up.root, T(1.55), T(2.3))
    low2 = CrabFront(None, 600, 1000, 0.85, eggs=True, mouth="smile")
    show(low2.root, T(2.3))
    key(low.root, T(0), 380, 1000, ease="lin"); key(low.root, T(1.5), 600, 1000)


def s_photo_berried():
    bgs.white()
    ui.photo("crab_eggs", None, 660, 520, 900, crop=(0.1, 0.05, 0.95, 0.95))
    Dog(None, 1480, 860, 0.44, eyes="dot", arms="chest", brows="raised")


def s_shore_fart():
    bgs.shoreline()
    c = CrabFront(None, 1240, 450, 0.32, col="#ff9a1a", belly="#2a4fb8")
    cl = fx.water_puddle_cloud(None, 1080, 470, 0.4)
    show(cl, T(1.63))
    key(cl, T(1.63), 1140, 470, s=0.2, ease="out"); key(cl, T(2.7), 1030, 480, s=1.0)


def s_crab_close():
    bgs.shoreline(None, -1400, -900, 2.4)
    CrabFront(None, 900, 1080, 1.6, col="#ff9a1a", belly="#2a4fb8", mouth="uh", lash=False)


def s_hatch():
    bgs.deep_blue()
    e = Egg(None, 600, 610, 130)
    show(e.root, None, T(0.79))
    z = Zoea(None, 600, 560, 0.9)
    show(z.root, T(0.79))
    key(z.root, T(0.79), 600, 600, s=0.4, ease="out"); key(z.root, T(1.3), 650, 520, s=1.0)
    key(z.root, T(1.31), 650, 520, ease="lin"); key(z.root, T(2.5), 780, 470)
    shell = group(None, 600, 640)
    shape(path("M-130,0 A130,130 0 0 0 130,0 L90,-20 L60,10 L20,-25 L-20,10 L-60,-25 L-100,5 Z"), "#ff9d0a", "#e07a00", 5, shell)
    show(shell, T(0.79), T(1.0))
    cam(T(0), 600, 600, 1.0, ease="lin"); cam(T(0.79), 620, 580, 1.05, ease="lin"); cam(T(2.5), 900, 460, 1.3)


def s_photo_zoea():
    bgs.white()
    ui.photo("zoea", None, 640, 520, 700, crop=(0.05, 0.0, 0.95, 1.0))
    Dog(None, 1480, 860, 0.44, eyes="dot", arms="chest")


def s_swarm():
    bgs.deep_blue()
    rnd = random.Random(9)
    for i in range(26):
        x, y = rnd.uniform(60, 1860), rnd.uniform(60, 1020)
        z = Zoea(None, x, y, rnd.uniform(0.18, 0.24), rot=rnd.uniform(-60, 60), flip=rnd.random() < 0.5)
        key(z.root, T(0), x, y, ease="lin"); key(z.root, T(2.83), x + rnd.uniform(-40, 40), y + rnd.uniform(-30, 30))


def s_swarm_eaten():
    bgs.deep_blue()
    rnd = random.Random(12)
    dots = []
    for row in range(14):
        for col in range(26):
            x, y = 40 + col * 74 + (row % 2) * 37, 40 + row * 74
            z = Zoea(None, x, y, 0.075, rot=rnd.uniform(-40, 40))
            dots.append((z, x, y))
    f = Fish(None, 2300, 560, 1.0)
    key(f.root, T(0.95), 2300, 560, ease="lin"); key(f.root, T(2.2), -500, 520)
    mt = Manta(None, 700, 1500, 1.1)
    key(mt.root, T(1.4), 800, 1500, ease="lin"); key(mt.root, T(2.68), 300, -600)
    for (z, x, y) in dots:
        d = (x - 900) ** 2 * 0.6 + (y - 800) ** 2
        if rnd.random() < 0.55:
            show(z.root, None, T(1.3 + min(1.3, d / 900000) + rnd.uniform(0, 0.2)))


import random

SHOTS = [
    (0.00, 2.46, s_boat),
    (2.46, 4.88, s_deck),
    (4.88, 10.59, s_bow),
    (10.59, 11.43, s_lift),
    (11.43, 13.05, s_aquarium_throw),
    (13.05, 14.22, s_sink),
    (14.22, 17.98, s_chain),
    (17.98, 21.10, s_challenger),
    (21.10, 24.36, s_hand_hold),
    (24.36, 27.44, s_photo_peacock),
    (27.44, 30.36, s_aquarium_toss),
    (30.36, 33.03, s_landing),
    (33.03, 34.70, s_face_close),
    (34.70, 36.79, s_photo_burrow),
    (36.79, 39.00, s_eyes_a),
    (39.00, 42.79, s_vision_dog),
    (42.79, 44.29, s_eyes_b),
    (44.29, 46.50, s_mantis_enters),
    (46.50, 47.21, s_rear),
    (47.21, 50.72, s_speed_clubs),
    (50.72, 52.93, s_photo_club),
    (52.93, 56.85, s_force),
    (56.85, 62.48, s_glass_crack),
    (62.48, 65.52, s_leak),
    (65.52, 65.90, s_vision_flash),
    (65.90, 69.15, s_vision_stick),
    (69.15, 72.45, s_ghost),
    (72.45, 74.62, s_cone),
    (74.62, 76.45, s_dodge_wait),
    (76.45, 79.66, s_counter),
    (79.66, 82.42, s_part_one),
    (82.42, 86.84, s_slow_strike),
    (86.84, 94.26, s_bubble),
    (94.26, 98.60, s_shockwave),
    (98.60, 100.66, s_float_far),
    (100.66, 106.19, s_float_near),
    (106.19, 109.69, s_club_spear),
    (109.69, 112.28, s_stabby),
    (112.28, 116.45, s_silhouettes),
    (116.45, 120.41, s_dog_talk([(1.2, "hip"), (2.6, "chest")], [(2.0, "closed"), (2.4, "dot")])),
    (120.41, 121.96, s_lore),
    (121.96, 123.46, s_crab_hat),
    (123.46, 125.40, s_dog_talk([(0.9, "present")], [])),
    (125.40, 129.25, s_lineup),
    (129.25, 131.50, s_dog_talk([(0.8, "point")], [(1.5, "closed")])),
    (131.50, 141.14, s_diagram),
    (141.14, 149.00, s_limbs),
    (149.00, 155.95, s_cycle_egg),
    (155.95, 159.74, s_berried),
    (159.74, 162.62, s_photo_berried),
    (162.62, 165.33, s_shore_fart),
    (165.33, 166.29, s_crab_close),
    (166.29, 168.46, s_cycle_larva),
    (168.46, 170.96, s_hatch),
    (170.96, 173.92, s_photo_zoea),
    (173.92, 176.75, s_swarm),
    (176.75, 179.43, s_swarm_eaten),
    (179.43, 180.10, s_dog_talk([], [])),
]
for i, (a, b, fn) in enumerate(SHOTS):
    if fn.__name__ == "fn":
        fn.__name__ = f"s_dog_{i:02d}"
