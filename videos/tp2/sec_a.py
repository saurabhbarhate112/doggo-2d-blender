"""Cold open 0:00-0:33: the empty roll, Grug bursts in, 300,000 years vs 135, into the time hole."""
from .common import *
from doggo import props2 as P

TILE = "#cdeee6"


def holder_close(f):
    """wall holder (bar + empty tube) inside frame group f; returns the tube"""
    shape(rrect(1050, 520, 260, 40, 14), "#c9ced6", INK, 9, f)
    for xx in (1070, 1290):
        stroke(line((xx, 540), (xx, 590)), "#c9ced6", 18, f)
    return P.tube_side(f, 1180, 610, 1.0)


# 1 -------------------------------------------------------------------------------- 0.00  "Oh no! Oh no!"
@shot
def s_hand_pat():
    f = frame(2.0, 1150, 600)
    S2.bathroom2(f)
    tb = holder_close(f)
    arm = group(f, 610, 820, rot=-17)
    stroke(line((0, 0), (520, 0)), INK, 10, arm)
    for i, tt in enumerate((0.05, 0.3, 0.55, 0.8)):
        key(arm, T(tt), rot=-17, ease="out")
        key(arm, T(tt + 0.1), rot=-21, ease="in")
        key(tb, T(tt + 0.1), rot=0, ease="const")
        key(tb, T(tt + 0.12), rot=(9 if i % 2 else -9), ease="const")
    wiggle(tb, 0.15, 1.0, 10, 2)
    for k, (x, y) in enumerate(((1180, 520), (1180, 700))):
        arc = group(f, x, y)
        stroke(smooth([(-120, 0), (0, -26 if k == 0 else 26), (120, 0)], closed=False), INK, 6, arc)
        shape(poly([(110, -14), (140, 4), (108, 16)]) if k == 0 else poly([(-110, -14), (-140, 4), (-108, 16)]), INK, None, 0, arc)
        show(arc, T(0.12), T(0.95))
    sfx(0.04, "tube_spin")
    drift(1.3, 1.0, 1.06)


# 2 -------------------------------------------------------------------------------- 1.30  (second "Oh no!")
@shot
def s_face_snap():
    f = frame(1.6, 900, 420)
    S2.bathroom2(f)
    shape(rect(-300, -300, 2520, 1700), "#0b1a2a", None, 0, alpha=0.25)
    fx.speed_lines(None, 960, 520, 34, 420, 1500, "#ffffff", seed=3)
    a = you(960, 1560, 3.2, eyes="dot", mouth="flat", arms="down")
    a.pose(0.04, eyes="pin", mouth="o", sq=0.12)
    a.pose(0.42, arms="face", mouth="scream", sq=0.1)
    a.shiver(0.5, 1.02, 3)
    for k, (x, y) in enumerate(((1250, 330), (1300, 470))):
        sw = A.sweat(None, x, y, 2.4)
        pop_in(sw, 0.3 + k * 0.12)
        key(sw, T(0.5 + k * 0.12), x, y, ease="in")
        key(sw, T(1.02), x + 10, y + 80)
    cam_punch(0.02, 1.14, 0.1)
    sfx(0.0, "boom", 2)


# 3 -------------------------------------------------------------------------------- 2.32  "You're on the toilet and..."
@shot
def s_search():
    S2.bathroom2(None, lamp=True)
    tl, lever = P.toilet2(None, 900, 1000, 1.0)
    shape(rrect(1050, 520, 260, 40, 14), "#c9ced6", INK, 9)
    for xx in (1070, 1290):
        stroke(line((xx, 540), (xx, 590)), "#c9ced6", 18)
    tb = P.tube_side(None, 1180, 610, 1.0)
    # open cabinet (shown when he opens it)
    op = group(None)
    shape(rrect(438, 308, 214, 264, 6), "#a9d7cc", INK, 6, op)
    for yy in (390, 480):
        shape(rect(446, yy, 198, 12), WHITE, INK, 4, op)
    stroke(smooth([(450, 314), (500, 360), (446, 400)], closed=False), WHITE, 3, op, alpha=0.8)
    stroke(smooth([(470, 314), (520, 340)], closed=False), WHITE, 3, op, alpha=0.8)
    shape(poly([(420, 290), (290, 330), (290, 560), (420, 590)]), WHITE, INK, 9, op)
    shape(poly([(410, 308), (306, 342), (306, 548), (410, 574)]), "#cfe9f6", INK, 5, op)
    show(op, T(0.22))
    a = you(900, 770, 1.3, legs="sit", eyes="pin", mouth="o", arms="down")
    P.bowl_front(None, 900, 1000, 1.0)
    a.face(0.0, True)
    a.pose(0.12, arms="pat", lean=-14, mouth="open", sq=0.06)
    sfx(0.2, "cabinet")
    mo, wings = P.moth(None, 540, 450, 0.7)
    show(mo, T(0.3))
    path_keys(mo, 0.3, 1.3, [(540, 450), (420, 300), (560, 180), (760, 120), (1000, -120)], jitter=8)
    P.frames_switch(wings, T(0.3), T(1.4), 2)
    sfx(0.3, "moth")
    a.pose(0.55, eyes="dead", mouth="frown", arms="down", lean=-6)
    a.face(1.0, False)
    a.pose(1.06, arms="reach", lean=12, eyes="pin", mouth="o")
    key(tb, T(1.3), 1180, 610, rot=0, ease="out")
    key(tb, T(1.5), 1090, 470, rot=-25)
    sfx(1.3, "whoosh")
    vignette(0.2)


# 4 -------------------------------------------------------------------------------- 4.08  "...the roll is empty!"  [gasp]
@shot
def s_telescope():
    f = frame(1.7, 900, 420)
    S2.bathroom2(f)
    FY = 1360
    a = you(900, FY, 2.7, arms="telescope", eyes="dot", mouth="flat")
    ex, ey = 900 + 34 * 2.7, FY - 316 * 2.7
    tube = P.tube_end(None, ex, ey, 0.82)
    eye = group(None, ex, ey)
    shape(circle(0, 0, 40), WHITE, INK, 5, eye)
    shape(circle(4, 2, 12), INK, None, 0, eye)
    show(tube, None, T(0.95))
    show(eye, None, T(0.95))
    mo, wings = P.moth(None, ex, ey, 0.15)
    show(mo, T(0.32), T(1.25))
    key(mo, T(0.32), ex, ey, s=0.15, ease="out")
    key(mo, T(0.9), ex + 520, ey - 330, s=1.9, ease="in")
    key(mo, T(1.25), ex + 1100, ey - 600, s=2.6)
    P.frames_switch(wings, T(0.32), T(1.25), 2)
    sfx(0.3, "wind_tube")
    sfx(0.32, "moth", -4)
    # tube comes down -> gasp face
    a.pose(0.95, arms="offer", eyes="pin", mouth="scream", sq=0.14)
    th = P.tube_side(None, 900 + 150 * 2.7, FY - 210 * 2.7, 0.9, -12)
    show(th, T(0.95))
    a.shiver(1.1, 1.72, 3)
    cam_punch(0.95, 1.08, 0.12)
    for k, (x, y) in enumerate(((620, 300), (1180, 250))):
        sw = A.sweat(None, x, y, 2.0)
        pop_in(sw, 1.05 + 0.1 * k)


# 5 -------------------------------------------------------------------------------- 5.80  "Relax, my soft modern friend!"
@shot
def s_wall_burst():
    S2.bathroom2(None, lamp=False)
    LX = 1060
    lampg = group(None, LX, -40)
    stroke(line((0, -600), (0, 100)), INK, 6, lampg)
    shape(smooth([(-80, 180, "k"), (80, 180, "k"), (40, 100, "k"), (-40, 100, "k")]), "#ffd23a", INK, 9, lampg)
    shape(ellipse(0, 184, 40, 12), "#fff6c8", INK, 6, lampg)
    tl, lever = P.toilet2(None, 760, 1000, 1.0)
    hole = P.wall_hole(None, 1460, 600, 0.95)
    show(hole, T(0.0))
    gr = grug(1460, 1000, 0.6, arms="hip|out", eyes="wide", mouth="grin")
    key(gr.vis, T(0.0), 1460, 1000, s=0.82, ease="out")
    key(gr.vis, T(0.35), 1400, 1010, s=1.0)
    gr.pose(0.38, eyes="dot", brows="soft", mouth="grin", sq=0.06)
    for i in range(9):
        c = P.tile_chunk(None, 1460, 600, 1.0, seed=i, col=TILE if i % 3 else "#63b8a6")
        toss(c, 0.0, 0.7, (i - 4) * 120, 420 + (i % 3) * 60, 260 + i * 20, spin=200 * (1 if i % 2 else -1))
    puff(None, 1460, 820, 0.05, n=8, r=60, spread=260, col="#e9e2d2", d=0.6)
    shake_at(0.0, 0.35, 18)
    sfx(0.0, "wall_smash")
    # the stickman jumps out of his skin onto the lamp
    a = you(760, 770, 1.15, legs="sit", eyes="dot", mouth="flat", arms="down")
    P.bowl_front(None, 760, 1000, 1.0)
    a.jump(0.1, h=120, d=0.32, dx=LX - 14 * 1.15 - 760, dy=(140 + 400 * 1.15) - 770,
           air=dict(legs="tiptoe", arms="cling", eyes="pin", mouth="scream"))
    sfx(0.1, "boing")
    wiggle(lampg, 0.45, 2.0, 5, 4)
    a.shiver(0.5, 2.0, 3)
    talk(gr, 0.4, 2.0, "grin", "smile")
    gr.pose(0.62, arms="hip|wave", sq=0.05)
    gr.set(1.36, eyes="happy")
    vignette(0.18)


# 6 -------------------------------------------------------------------------------- 7.82  "I'm Grug, I'm a caveman,"
@shot
def s_name_tag():
    S2.white_stage(None, 1040, 960, 380)
    gr = grug(960, 1040, 0.95, arms="hold|hold", eyes="dot", mouth="grin")
    talk(gr, 0.0, 1.72, "grin", "smile")
    sl = P.name_slab(gr.g, 0, -345 * 0.95, 0.88)
    drop_in(sl, 0.18, 700, 0.12, 0.1)
    gr.hit(0.3, 0.12)
    gr.shiver(0.34, 0.6, 3, rot=2)
    shake_at(0.3, 0.2, 10)
    sfx(0.28, "stone_thud")
    gr.pose(0.66, lean=-5, eyes="happy", brows="raised", sq=0.06)
    for k, (x, y) in enumerate(((620, 330), (1320, 300), (1260, 520))):
        sp = group(None, x, y)
        A.sparkle4(sp, 0, 0, 34, "#ffd23a")
        pop_in(sp, 0.72 + 0.08 * k)
    sfx(0.7, "sparkle", -4)


# 7 -------------------------------------------------------------------------------- 9.54  "and I have news!"
@shot
def s_news_lean():
    bg = S2.burst_bg(None, "#ffe066", "#ffb23a")
    key(bg, T(0), rot=0, ease="lin")
    key(bg, T(2.0), rot=8)
    gr = grug(960, 450 + 690 * 1.5, 1.5, arms="hip|hip", eyes="dot", mouth="grin")
    talk(gr, 0.0, 0.95, "grin", "smile")
    gr.pose(0.95, eyes="wide", brows="raised", mouth="shout", sq=0.08)
    gr.set(1.4, mouth="grin")
    cam(T(0.86), 960, 540, 1.0, ease="out")
    cam(T(1.06), 960, 470, 1.42, ease="ease")
    cam(T(1.98), 960, 470, 1.46)
    sfx(0.9, "whoosh_big", -2)


# 8 -------------------------------------------------------------------------------- 11.52  "Humans have been around for about 300,000 years."
QUEUE = ["caveman", "caveman", "egypt", "roman", "roman", "knight", "knight", "pirate", "cowboy", "victorian",
         "victorian", "modern"]


def era_landmarks(g):
    # cave
    shape(smooth([(-400, 860), (-300, 420), (0, 300), (300, 380), (520, 600), (600, 860)]), "#9a9cab", INK, 9, g)
    shape(smooth([(100, 860, "k"), (110, 640), (220, 560), (330, 640), (350, 860, "k")]), "#2a1f2b", INK, 8, g)
    # pyramid
    shape(poly([(900, 860), (1250, 420), (1600, 860)]), "#e8c374", INK, 9, g)
    for k in range(1, 6):
        y = 860 - k * 75
        stroke(line((900 + k * 60, y), (1600 - k * 60, y)), "#c9a35a", 6, g)
    # roman columns
    for k in range(4):
        x = 1900 + k * 170
        shape(rect(x - 40, 480, 80, 380), "#fbf7ee", INK, 8, g)
        for j in (-20, 0, 20):
            stroke(line((x + j, 500), (x + j, 840)), "#e2d6bf", 5, g)
    shape(poly([(1820, 480), (2470, 480), (2145, 360)]), "#fbf7ee", INK, 8, g)
    # castle
    shape(rect(2750, 380, 380, 480), "#a9a9b2", INK, 9, g)
    for k in range(5):
        shape(rect(2750 + k * 80, 340, 60, 50), "#a9a9b2", INK, 8, g)
    shape(path("M2880,860 L2880,700 A60,60 0 0 1 3000,700 L3000,860 Z"), "#4a3a2a", INK, 8, g)
    # saloon
    shape(rect(3450, 500, 460, 360), "#b07a45", INK, 9, g)
    shape(rect(3410, 470, 540, 70), "#8a5528", INK, 8, g)
    text("SALOON", 3680, 506, 48, FONT_TITLE, "#ffe066", parent=g)
    # city
    for k, (h, c) in enumerate(((420, "#7f8fa6"), (560, "#94a3b8"), (360, "#6b7a90"), (500, "#a3b1c4"))):
        x = 4150 + k * 190
        shape(rect(x, 860 - h, 170, h), c, INK, 8, g)
        for r in range(int(h / 70)):
            for cc in range(2):
                shape(rect(x + 30 + cc * 70, 860 - h + 30 + r * 70, 40, 36), "#ffe9a3", None, 0, g)


@shot
def s_queue():
    W_ = 5200
    world = group(None, 0, 0)
    shape(rect(-600, -600, W_ + 1200, 1500), Grad([(0, "#8fd0f5"), (1, "#e9f6fc")], (0, -200), (0, 820)), None, 0, world)
    era_landmarks(world)
    shape(rect(-600, 860, W_ + 1200, 400), "#d8c9a6", INK, 8, world)
    for x in range(-600, W_ + 600, 150):
        stroke(line((x, 900), (x + 60, 900)), "#c4b38c", 6, world)
    pd = P.pedestal(world, 4900, 990, 0.75)
    A.tp_roll(world, 4900, 990 - 430 * 0.75, 0.75, "full")
    rnd = random.Random(4)
    for i, c in enumerate(QUEUE):
        x = 260 + i * 380
        a = you(x, 980, 1.05, parent=world, costume=c, eyes=rnd.choice(["worried", "pin", "dot"]),
                mouth=rnd.choice(["grit", "wobble", "flat"]), arms=rnd.choice(["hug2", "hips", "rub"]), legs="cross")
        a.ch.ensure("legs", "cross2")
        ph = rnd.randint(0, 3)
        f = T(0) + ph
        k = 0
        while f < T(3.1):
            a.ch.sw["legs"].at(f, "cross" if k % 2 == 0 else "cross2")
            key(a.g, f, 0, (-10 if k % 2 == 0 else 0), ease="const")
            f += 5
            k += 1
    key(world, T(0), 0, 0, ease="inout")
    key(world, T(3.04), -(4900 - 1300), 0)
    sfx(0.0, "crowd_queue")
    sfx(0.05, "whoosh_big", -6)


# 9 -------------------------------------------------------------------------------- 14.56  "The toilet paper roll?"
@shot
def s_pedestal():
    S2.full(None, "#1b1f3a")
    shape(rect(-300, 860, 2520, 400), "#262b4d", INK, 8)
    P.spotlight(None, 960, -120, 900, 330, 70, 0.3)
    glow = group(None, 960, 380)
    A.holy_glow(glow, 0, 0, 330, "#fff3a6", 16, 0.5)
    key(glow, T(0), rot=0, ease="lin")
    key(glow, T(1.4), rot=25)
    P.pedestal(None, 960, 990, 1.0)
    roll = A.tp_roll(None, 960, 990 - 430, 1.2, "full")
    pop_in(roll, 0.0, 0.3, 0.6, 1.08)
    for k, (x, y, r) in enumerate(((780, 300, 30), (1160, 250, 24), (1110, 460, 18), (830, 470, 16))):
        sp = group(None, x, y)
        A.sparkle4(sp, 0, 0, r, "#fff27a")
        pop_in(sp, 0.15 + 0.1 * k)
    rnd = random.Random(2)
    for i in range(6):
        x = 200 + i * 300 + (300 if i > 2 else 0) - 150
        if 700 < x < 1220:
            continue
        hd = group(None, x, 1120)
        shape(circle(0, 0, 110), "#0d1026", None, 0, hd)
        for sd in (-1, 1):
            shape(circle(sd * 34, -20, 14), WHITE, None, 0, hd)
            shape(circle(sd * 34 + 4, -24, 5), INK, None, 0, hd)
    drift(1.32, 1.0, 1.06, 960, 520)
    sfx(0.0, "choir")


# 10 ------------------------------------------------------------------------------- 15.88  "About 135."
@shot
def s_sliver():
    S2.full(None, WHITE)
    bar, sx = P.time_bar(None, 110, 540, 1700, 130)
    drop_in(bar, 0.0, 400, 0.12, 0.08)
    shake_at(0.12, 0.2, 10)
    sfx(0.1, "stone_thud", -2)
    for k, (x, lbl) in enumerate(((110, "300,000 years ago"), (1810, "today"))):
        tg = text(lbl, x, 400, 44, FONT_HAND, "#555555", align="LEFT" if k == 0 else "RIGHT")
        pop_in(tg, 0.25 + 0.1 * k)
    fly = group(None, 1810 - 3, 540)
    A.fly(fly, 0, 0, 0.34)
    path_keys(fly, 0.55, 1.15, [(1600, 300), (1700, 420), (1760, 380), (1820, 470), (1807, 540)], jitter=4)
    show(fly, T(0.55))
    wiggle(fly, 1.2, 2.0, 8, 3)
    sfx(0.55, "fly_buzz")
    cam(T(0.6), 960, 540, 1.0, ease="cout")
    cam(T(0.95), 1700, 540, 4.0, ease="ease")
    cam(T(2.0), 1760, 540, 4.6)
    sfx(0.6, "whoosh", -2)


# 11-13 ---------------------------------------------------------------------------- 17.90  "So for more than 99.9% of human history..."
def reach_wall(setfn, costume, seat_col, t_pin=0.62):
    setfn(None)
    shape(rrect(560, 700, 360, 70, 16), seat_col, INK, 9)
    shape(rect(600, 770, 280, 130), mix(seat_col, "#000000", 0.15), INK, 9)
    a = you(740, 845, 1.45, costume=costume, legs="sit", arms="pat", eyes="dot", mouth="smile")
    wiggle(a.ch.arms, 0.04, t_pin - 0.05, 4, 3)
    for tt in (0.1, 0.3):
        sfx(tt, "knock", -10)
    a.pose(t_pin, eyes="pin", mouth="o", arms="down", lean=0, sq=0.1)
    a.tilt(t_pin, -6)
    cam_punch(t_pin, 1.1, 0.1, 760, 520)


@shot
def s_reach_cave():
    reach_wall(S2.cave_wall, "caveman", "#9a9cab")


@shot
def s_reach_rome():
    reach_wall(S2.marble_wall, "roman", "#f3ead8", 0.5)


@shot
def s_reach_knight():
    reach_wall(S2.castle_wall, "knight", "#8a5528", 0.5)


# 14 ------------------------------------------------------------------------------- 21.24  "nobody had any."
@shot
def s_nobody():
    S2.full(None, "#eef3f8")
    shape(rect(-300, 900, 2520, 400), "#dfe6ee", INK, 8)
    cast = []
    for i, c in enumerate(("caveman", "roman", "knight")):
        a = you(560 + i * 400, 960, 1.3, costume=c, arms="down", eyes="dot", mouth="flat")
        a.pose(0.5 + i * 0.04, arms="shrug", mouth="frown", eyes="worried", sq=0.1)
        cast.append(a)
    drift(1.36, 1.0, 1.04)


# 15 ------------------------------------------------------------------------------- 22.60  "Zero rolls!"
@shot
def s_zero():
    S2.white_stage(None, 1080, 960, 0)
    gr = grug(960, 1131, 1.25, arms="hold|hold", eyes="half", brows="soft", mouth="flat")
    z = P.tube_end(None, 960, 1131 - 345 * 1.25, 2.1)
    pop_in(z, 0.0, 0.22, 0.6, 1.06)
    talk(gr, 0.0, 0.8, "o", "flat")
    gr.set(0.7, mouth="flat", eyes="half")
    sfx(0.05, "sad_trombone")
    drift(1.06, 1.0, 1.03)


# 16 ------------------------------------------------------------------------------- 23.66  "And yet, here we all are!"
@shot
def s_group_photo():
    world = group(None, 960, 540)
    inner = group(world, -960, -540)
    S2.full(inner, "#bfe3ff")
    shape(circle(960, 520, 900), Grad([(0, "#ffffff", 0.8), (1, "#ffffff", 0.0)], (960, 520), radial=True, r=900), None, 0, inner)
    shape(rect(-300, 900, 2520, 400), "#9fcdf0", INK, 8, inner)
    rnd = random.Random(6)
    for i in range(40):
        c = shape(rect(-9, -5, 18, 10), rnd.choice(["#ff5a4a", "#ffd23a", "#3d8bfd", "#5bd36a", "#ff8fb1"]), None, 0,
                  group(inner, rnd.uniform(0, 1920), rnd.uniform(-100, 700), rot=rnd.uniform(0, 180)))
    back = [("egypt", 360), ("pirate", 620), ("cowboy", 1300), ("victorian", 1560)]
    front = [("caveman", 250), ("roman", 520), ("knight", 1400), ("modern", 1670)]
    for row, y, s_ in ((back, 860, 1.0), (front, 1000, 1.1)):
        for c, x in row:
            a = you(x, y, s_, parent=inner, costume=c, arms="wave2", eyes="closed", mouth="grin")
            a.pose(0.1 + rnd.uniform(0, 0.2), arms=rnd.choice(["wave2", "thumbs", "up"]), sq=0.1)
            a.jump(0.3 + rnd.uniform(0, 0.3), h=60, d=0.3)
    gr = grug(960, 1010, 0.66, parent=inner, arms="up|up", eyes="happy", mouth="laugh")
    gr.jump(0.25, h=80, d=0.34)
    sfx(0.05, "party_horn")
    tf = 1.54
    flash = shape(rect(-300, -300, 2520, 1700), WHITE, None, 0)
    show(flash, T(tf), T(tf + 0.16))
    border = group(None)
    shape(path("M-400,-400 L2320,-400 L2320,1480 L-400,1480 Z M80,60 L1840,60 L1840,900 L80,900 Z"), "#fbfaf6", None, 0, border)
    shape(rect(80, 60, 1760, 840), None, "#d9d3c4", 6, border)
    show(border, T(tf + 0.16))
    key(world, T(tf + 0.15), 960, 540, rot=0, s=1.0, ease="const")
    key(world, T(tf + 0.16), 960, 520, rot=-2.5, s=0.92, ease="const")
    key(border, T(tf + 0.16), rot=0, ease="const")
    sfx(tf, "shutter")


# 17 ------------------------------------------------------------------------------- 25.92  "So how did ancient humans survive without toilet paper?"
@shot
def s_title():
    bg = S2.burst_bg(None, "#7fd0ff", "#3a8fe0")
    key(bg, T(0), rot=0, ease="lin")
    key(bg, T(2.6), rot=-10)
    s1 = P.slab(None, 960, 330, 1500, 230, 1.0, -2, seed=11)
    P.carved(s1, "HOW DID ANCIENT HUMANS", 0, 6, 122)
    drop_in(s1, 0.0, 700, 0.14, 0.08)
    s2 = P.slab(None, 960, 640, 1800, 250, 1.0, 1.5, seed=12)
    P.carved(s2, "SURVIVE WITHOUT TOILET PAPER?", 0, 8, 104, "#7a1f2b")
    drop_in(s2, 1.34, 700, 0.14, 0.08)
    for tt in (0.14, 1.48):
        shake_at(tt, 0.22, 14)
        sfx(tt - 0.02, "stone_thud")
    gr = grug(1740, 1300, 0.6, arms="hip|scratch", eyes="side", brows="worried", mouth="flat")
    key(gr.vis, T(0), 1740, 1460, ease="out")
    key(gr.vis, T(0.5), 1740, 1300)


# 18 ------------------------------------------------------------------------------- 28.44  "Let's find out, personally,"
@shot
def s_scheme():
    S2.full(None, "#2a1440")
    shape(circle(960, 700, 900), Grad([(0, "#6a2fa0", 0.9), (1, "#2a1440", 0.0)], (960, 700), radial=True, r=900), None, 0)
    shape(poly([(760, 1200), (1160, 1200), (1500, -200), (420, -200)]), "#7dff9a", None, 0, alpha=0.08)
    gr = grug(960, 460 + 690 * 1.4, 1.4, arms="pray|pray", eyes="half", brows="smug", mouth="smirk")
    gr.shiver(0.05, 1.2, 2, every=3, rot=0.6)
    talk(gr, 0.0, 2.3, "teeth", "smirk")
    gr.pose(1.34, lean=4, eyes="half", brows="angry", sq=0.06)
    cam(T(1.25), 960, 540, 1.0, ease="out")
    cam(T(1.5), 960, 480, 1.25, ease="ease")
    cam(T(2.26), 960, 480, 1.28)
    sfx(1.3, "whoosh", -4)
    vignette(0.4)


# 19 ------------------------------------------------------------------------------- 30.70  "into the time hole..."
@shot
def s_flush_pull():
    S2.bathroom2(None, lamp=True)
    tl, lever = P.toilet2(None, 760, 1000, 0.85)
    lx, ly = 760 + 112 * 0.85, 1000 - 552 * 0.85
    seat = 1000 - 360 * 0.85
    with clipping(("rect", -400, -400, 2320, seat + 14)):
        a = you(760, seat + 100 * 1.1, 1.1, legs="sit", arms="down", eyes="worried", mouth="wobble")
        for slot, vals in (("eyes", ("pin", "closed")), ("mouth", ("scream",)), ("arms", ("flail",))):
            for v in vals:
                a.ch.ensure(slot, v)
    P.bowl_front(None, 760, 1000, 0.85)
    hx, hy = hand_pos("sign", 1)
    gs = 0.62
    gr = grug(lx + 60 * 0.85 + hx * gs, ly - hy * gs, gs, flip=True, arms="hip|sign", eyes="half", brows="smug", mouth="smirk")
    gr.pose(0.2, arms="hip|rest", lean=10, eyes="happy", mouth="laugh", sq=0.1)
    key(lever, T(0.18), rot=0, ease="out")
    key(lever, T(0.26), rot=40)
    sfx(0.2, "lever")
    sfx(0.26, "flush")
    a.pose(0.3, eyes="pin", mouth="scream", arms="flail", sq=0.08)
    key(a.vis, T(0.35), sx=1, sy=1, ease="in")
    key(a.g, T(0.35), 0, 0, rot=0, ease="in")
    key(a.g, T(0.94), 0, 140, rot=-260)
    key(a.vis, T(0.94), sx=0.6, sy=0.6)
    for i in range(10):
        dr = group(None, 760, 1000 - 360 * 0.85)
        shape(ellipse(0, 0, 18, 26), "#7ec3f0", INK, 5, dr)
        toss(dr, 0.28, 0.6, (i - 4.5) * 70, 120, 140 + (i % 3) * 50)
        show(dr, T(0.28), T(0.88))
    shake_at(0.26, 0.6, 12)
    talk(gr, 0.0, 1.0, "laugh", "grin", nods=False)


# 20 ------------------------------------------------------------------------------- 31.64  "...you go!"  [whoosh]
@shot
def s_vortex():
    S2.full(None, "#cdeee6")
    bowl, sw = P.bowl_top(None, 960, 540, 1.0)
    key(sw, T(0), rot=0, ease="lin")
    key(sw, T(1.62), rot=-900)
    a = you(0, 0, 0.75, parent=sw, arms="flail", legs="float", eyes="spiral", mouth="scream")
    pts = []
    for i in range(14):
        ang = math.radians(i * 52)
        r = 300 * (1 - i / 14)
        pts.append((math.cos(ang) * r, math.sin(ang) * r * 1.1 + 100))
    path_keys(a.vis, 0.0, 1.25, pts)
    key(a.vis, T(0.0), sx=1, sy=1, ease="in")
    key(a.vis, T(1.25), sx=0.05, sy=0.05)
    show(a.vis, None, T(1.26))
    a.spin(0.0, 1.25, 1080)
    speed_burst(0.0, 1.62, 960, 580, WHITE, 26)
    sfx(0.0, "vortex")
    sfx(0.5, "slide_down", -4)
    wh = shape(rect(-300, -300, 2520, 1700), WHITE, None, 0)
    show(wh, T(1.45))
    fade(wh, T(1.45), T(1.62), 0.0, 1.0)
