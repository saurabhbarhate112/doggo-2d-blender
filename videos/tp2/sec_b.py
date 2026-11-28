"""LEVEL 1 Stone Age, 0:33-1:03: landing face-first, no paper / plumbing / doors, the bad news, the empty
evidence bag, the crumbling leaf, the squirrel, the wiping menu and the ice-cold wet wipe.
Rules (FIX_PLAN_2): pose-to-pose with holds, no shape warping, no idle motion, big detailed subjects, soft effects."""
from .common import *
from doggo import props2 as P

SNOWPUFF = "#e3eef8"


def snow_head(a):
    """a little cap of snow on the stickman's head (child of the head, so it follows nods)"""
    h = a.ch.head
    shape(smooth([(-74, -134), (-34, -176), (20, -174), (70, -138), (34, -150), (0, -140), (-38, -150)]), "#eef6fd", INK, 6, h)
    shape(smooth([(-40, -158), (0, -170), (30, -164), (0, -158)]), WHITE, None, 0, h)


# 21 ------------------------------------------------------------------------------- 33.26  "Welcome to my neighborhood,"
@shot
def s_landing():
    S2.snowscape(None)
    S2.snowfall(group(None), T(0), T(1.8), n=24, area=(-100, -200, 2020, 860), every=3)
    pt = S2.sky_portal(None, 1000, 170, 0.2)
    pop_in(pt, 0.0, 0.25, 0.2, 1.2)
    key(pt, T(0), rot=0, ease="lin")
    key(pt, T(1.0), rot=-300)
    key(pt, T(0.9), sx=1.0, sy=1.0, ease="in")
    key(pt, T(1.1), sx=0.01, sy=0.01)
    a = you(1000, 612, 1.0, arms="flail", legs="float", eyes="spiral", mouth="scream")
    show(a.vis, T(0.12))
    f0, f1 = T(0.12), T(0.55)
    for f in list(range(f0, f1, 2)) + [f1]:
        u = (f - f0) / (f1 - f0)
        key(a.g, f, 0, (170 - 612 - 120) * (1 - u * u), rot=900 * u, ease="const")
    a.crot = 900
    a.ch.ensure("legs", "run")
    for f in range(T(0.62), T(1.76), 4):
        a.ch.sw["legs"].at(f, "run" if (f // 4) % 2 else "float")
    a.set(0.55, arms="out", eyes="dead")
    mound = group(None, 1000, 900)
    shape(smooth([(-300, 150), (-250, 40), (-160, -24), (-60, -50), (60, -48), (170, -22), (260, 40), (310, 150)]), WHITE, INK, 8,
          mound)
    shape(smooth([(-170, 0), (-60, -34), (40, -32), (150, 0), (40, -14), (-60, -16)]), "#dceaf6", None, 0, mound)
    show(mound, T(0.55))
    puff(None, 1000, 880, 0.55, n=5, r=56, spread=260, col=SNOWPUFF, d=0.5)
    shake_at(0.55, 0.2, 12)
    sfx(0.1, "slide_down", -2)
    sfx(0.55, "snow_plop")
    gr = grug(1430, 1010, 0.62, arms="hip|wave", eyes="happy", mouth="grin", flip=True)
    show(gr.vis, T(0.78))
    motion_streaks(None, 1560, 760, 0.78, 0.92, 300, 4, dirx=-1)
    sfx(0.76, "zip", -4)
    talk(gr, 0.78, 1.76, "grin", "smile")
    gr.pose(1.25, arms="hip|present", eyes="dot")
    vignette(0.15)


# 22 ------------------------------------------------------------------------------- 35.02  "20,000 years ago."
@shot
def s_level1():
    card, (w1, w2, w3) = S2.era_card(None)
    for w, tt in ((w1, 0.0), (w2, 0.28), (w3, 0.72)):
        pop_in(w, tt, 0.2, 0.4, 1.1)
    sfx(0.0, "pop")
    sfx(0.28, "boom", -8)
    sfx(0.72, "pop", -4)


# 23 ------------------------------------------------------------------------------- 36.80  "No paper,"
@shot
def s_no_paper():
    S2.cave_wall(None)
    P.rock_niche(None, 1150, 560, 1.2)
    a = you(1150 - 215 * 1.4, 560 + 245 * 1.4, 1.4, arms="pat", eyes="dot", mouth="flat")
    snow_head(a)
    b, wings = P.bat(None, 1150, 560, 0.25)
    show(b, T(0.2))
    key(b, T(0.2), 1150, 560, s=0.25, ease="out")
    key(b, T(0.55), 980, 380, s=1.1, ease="in")
    key(b, T(0.94), 500, 60, s=1.9)
    P.frames_switch(wings, T(0.2), T(0.94), 2)
    sfx(0.18, "bat")
    a.pose(0.24, arms="flail", eyes="pin", mouth="scream", lean=-16, dx=-70, pop=14)
    a.shiver(0.4, 0.94, 2)


# 24 ------------------------------------------------------------------------------- 37.74  "no plumbing,"
@shot
def s_no_plumbing():
    S2.snowscape(frame(1.7, 420, 620))
    sx_, top = 1010, 20
    sn, head = P.hanging_snake(None, sx_, top, 470, 1.0)
    shape(smooth([(-300, -300), (2220, -300), (2220, 90), (1500, 130), (1100, 100), (700, 140), (200, 104), (-300, 130)]),
          "#7d7f90", INK, 10)
    shape(smooth([(-300, -300), (2220, -300), (2220, 40), (1400, 70), (800, 50), (-300, 70)]), "#8f91a2", None, 0)
    a = you(sx_ - 8 * 1.3, 945, 1.3, arms="pull", eyes="dot", mouth="smile")
    snow_head(a)
    for tt in (0.06, 0.28):
        key(sn, T(tt), sx_, top, ease="const")
        key(sn, T(tt) + 2, sx_, top + 30, ease="const")
        key(sn, T(tt) + 5, sx_, top, ease="const")
        a.pose(tt + 0.08, dy=24, pop=0)
        a.pose(tt + 0.2, dy=0, pop=0)
    sfx(0.1, "lever", -6)
    key(head, T(0.45), 0, -80, ease="out")
    key(head, T(0.62), -150, 330, ease="const")
    sfx(0.55, "hiss")
    a.pose(0.66, eyes="pin", mouth="o", pop=10)
    a.shiver(0.75, 1.06, 2)


# 25 ------------------------------------------------------------------------------- 38.80  "no doors."
@shot
def s_no_doors():
    S2.snowscape(None)
    door, panel = P.lone_door(None, 1150, 900, 1.0)
    a = you(860, 1000, 1.35, arms="knock", eyes="dot", mouth="smile")
    snow_head(a)
    for tt in (0.08, 0.26):
        a.pose(tt, lean=4, pop=4)
        a.pose(tt + 0.08, lean=0, pop=0)
        sfx(tt, "knock")
    key(panel, T(0.5), rot=0, ease="in")
    key(panel, T(0.72), rot=90, ease="const")
    key(panel, T(0.72) + 2, rot=84, ease="const")
    key(panel, T(0.72) + 4, rot=90, ease="const")
    puff(None, 1520, 890, 0.72, n=5, r=56, spread=280, col=SNOWPUFF, d=0.45)
    shake_at(0.72, 0.18, 12)
    sfx(0.7, "door_fall")
    a.pose(0.98, arms="shrug", eyes="dot", mouth="flat")
    a.tilt(0.98, 6, 0.04)


# 26 ------------------------------------------------------------------------------- 40.04  "Now, the bad news."
@shot
def s_bad_news():
    S2.full(None, "#16233f")
    for k in range(12):
        stroke(line((k * 180, 0), (k * 180, 1080)), "#1f3158", 4)
    for k in range(6):
        stroke(line((0, k * 180), (1920, k * 180)), "#1f3158", 4)
    shape(circle(960, 420, 520), Grad([(0, "#3f6fd1", 0.55), (1, "#3f6fd1", 0.0)], (960, 420), radial=True, r=520), None, 0)
    gr = grug(960, 1040, 0.92, arms="hold|hold", eyes="half", brows="worried", mouth="flat")
    tab = P.slab(gr.g, 0, -385 * 0.92, 300, 200, 0.7, -4, seed=31)
    for k in range(3):
        stroke(line((-100, -50 + k * 44), (90 - k * 30, -50 + k * 44)), "#6b6f7b", 9, tab)
    talk(gr, 0.1, 1.6, "o", "flat", nods=False)
    P.news_desk(None, 960, 1100, 1.0)
    lt, tk = P.lower_third(None)
    key(lt, T(0.12), -1400, 0, ease="out")
    key(lt, T(0.32), 0, 0)
    key(tk, T(0), 40, 965, ease="lin")
    key(tk, T(1.62), -260, 965)
    sfx(0.0, "news")


# 27 ------------------------------------------------------------------------------- 41.66  "There's basically no direct evidence..."
@shot
def s_dig():
    P.dig_site(None)
    a = you(900, 900, 1.25, costume="explorer", legs="kneel2", arms="brush", eyes="dot", mouth="flat")
    bx, by = hand("brush")
    br = P.brush(a.g, bx * 1.25, by * 1.25, 1.0, 30)
    show(br, None, T(1.84))
    for tt in (0.2, 0.55, 0.9, 1.25, 1.6):
        key(a.ch.arms, T(tt), rot=0, ease="const")
        key(a.ch.arms, T(tt) + 4, rot=-6, ease="const")
        key(br, T(tt), rot=30, ease="const")
        key(br, T(tt) + 4, rot=14, ease="const")
    key(a.ch.arms, T(1.84), rot=0, ease="const")
    for k in range(3):
        puff(None, 1110 + k * 40, 890, 0.25 + k * 0.5, n=3, r=26, spread=90, col="#c9a27a", d=0.45, seed=k, up=20)
    sfx(0.2, "brush")
    sfx(1.0, "brush", -2)
    lx, ly = hand("lift")
    bag = P.evidence_bag(a.g, lx * 1.25, ly * 1.25 - 70, 0.95)
    show(bag, T(1.86), T(3.1))
    a.pose(1.86, legs="stand", arms="lift", eyes="closed", mouth="grin", dy=-10, pop=12)
    a.pose(2.6, eyes="side", mouth="flat", pop=0)
    a.pose(3.1, arms="shrug", eyes="dot", mouth="frown")
    sfx(2.9, "crickets", -2)


# 28 ------------------------------------------------------------------------------- 45.50  "Funny thing, used leaves don't fossilize very well."
@shot
def s_crumble():
    f = frame(1.5, 960, 560)
    P.dig_site(f)
    FY = 1100
    a = you(820, FY, 2.3, costume="explorer", arms="offer", eyes="closed", mouth="grin")
    hx, hy = hand("offer")
    lf = group(a.g, hx * 2.3 + 30, hy * 2.3 - 90)
    P.leaf2(lf, 0, 0, 0.9, -25, base="#9a6a36", light="#b8864a", vein="#6b4a22", stem="#5a3a1a")
    sp = group(None, 1300, 260)
    A.sparkle4(sp, 0, 0, 40, "#ffd23a")
    pop_in(sp, 0.1)
    show(sp, T(0.1), T(1.48))
    sfx(0.1, "sparkle", -4)
    show(lf, None, T(1.48))
    rnd = random.Random(3)
    cx, cy = 820 + hx * 2.3 + 30, FY + hy * 2.3 - 90
    for i in range(18):
        d = group(None, cx + rnd.uniform(-70, 70), cy + rnd.uniform(-110, 110))
        shape(poly([(-10, -8), (12, -6), (6, 10)]), rnd.choice(["#8a5a33", "#a8763f", "#6b4a2a"]), None, 0, d)
        show(d, T(1.48))
        toss(d, 1.48, 0.7, rnd.uniform(-160, 160), rnd.uniform(250, 420), rnd.uniform(40, 120), spin=rnd.uniform(-300, 300))
    puff(None, cx, cy, 1.48, n=4, r=60, spread=140, col="#c9a27a", d=0.6, up=10)
    sfx(1.46, "crumble")
    a.pose(1.5, eyes="pin", mouth="o", arms="down", pop=10)
    cloud = group(None, 900, 390)
    shape(blob(0, 0, 110, seed=8), "#c9a27a", None, 0, cloud, alpha=0.75)
    shape(blob(-30, -20, 60, seed=9), "#dcc0a0", None, 0, cloud, alpha=0.75)
    show(cloud, T(1.95), T(2.45))
    pop_in(cloud, 1.95, 0.2, 0.4, 1.05)
    a.pose(2.15, eyes="closed", mouth="o", lean=-10, pop=0)
    a.pose(2.45, eyes="closed", mouth="scream", lean=14, pop=16)
    puff(None, 960, 420, 2.45, n=5, r=70, spread=320, col="#dcc0a0", d=0.5, up=0)
    sfx(2.36, "sneeze")
    shake_at(2.45, 0.16, 10)
    a.pose(2.85, eyes="dead", mouth="flat", lean=4, pop=0)


# 29 ------------------------------------------------------------------------------- 48.74  "...people used whatever was nearby."
@shot
def s_grab():
    S2.snowscape(frame(1.6, 960, 700))
    SC = 1.7
    a = you(880, 1080, SC, legs="squat", arms="down", eyes="dot", mouth="flat")
    a.place(0, dy=10)
    P.bush(None, 880, 1100, 1.55)
    a.pose(0.2, eyes="side", pop=0)
    a.face(0.75, True)
    a.face(1.2, False)
    a.pose(1.72, arms="grab", eyes="side", pop=6)
    gx, gy = hand("grab")
    ox, oy = hand("offer")
    pc = P.pinecone(a.g, ox * SC + 10, oy * SC - 30, 1.3, 20)
    show(pc, T(2.12), T(2.5))
    sfx(2.1, "rustle")
    a.pose(2.12, arms="offer", eyes="squint", pop=6)
    pc2 = P.pinecone(None, 880 + ox * SC + 10, 1090 + oy * SC - 30, 1.3, 20)
    show(pc2, T(2.5))
    toss(pc2, 2.5, 0.5, 600, 300, 240, spin=500)
    sfx(2.5, "whoosh", -4)
    a.pose(2.62, arms="grab", eyes="side", pop=4)
    lx, ly = hand("lift")
    sq_ = P.squirrel(a.g, lx * SC + 30, ly * SC + 40, 1.0, "angry")
    sq_.rotation_euler.z = math.radians(180)
    show(sq_, T(3.0))
    a.pose(3.0, arms="lift", eyes="dot", pop=8)
    sfx(3.04, "squirrel")
    a.pose(3.3, eyes="pin", mouth="scream", pop=10)
    for tt in (3.4, 3.62, 3.84):
        key(sq_, T(tt), rot=180, ease="const")
        key(sq_, T(tt) + 3, rot=168, ease="const")
    a.shiver(3.4, 4.16, 2)


# 30-34 ---------------------------------------------------------------------------- 52.90  "Leaves, grass, moss, smooth stones, water from a stream."
def menu_shot(c1, c2, prop, react, s_snd, t_react=0.28):
    S2.burst_bg(None, c1, c2, cx=620)
    shape(circle(620, 520, 330), Grad([(0, "#ffffff", 0.85), (1, "#ffffff", 0.0)], (620, 520), radial=True, r=330), None, 0)
    pg = group(None, 620, 520)
    prop(pg)
    pop_in(pg, 0.0, 0.2, 0.4, 1.12)
    a = you(1330, 1010, 1.55, arms="down", eyes="dot", mouth="smile")
    a.face(0.0, True)
    react(a, t_react)
    sfx(t_react, s_snd)
    return a


@shot
def s_r_leaf():
    def react(a, t):
        a.pose(t, arms="thumbs", eyes="closed", mouth="grin", pop=10)
    menu_shot("#c8f08a", "#5fbf4a", lambda g: P.leaf2(g, 0, 0, 1.5, -25), react, "pop", 0.3)
    sfx(0.02, "rustle")


@shot
def s_r_grass():
    def react(a, t):
        a.pose(t, arms="scratch", eyes="squint", mouth="grit", lean=6, pop=10)
        a.shiver(t + 0.05, 0.82, 3)
        for k in range(3):
            m = group(None, 1330 + 60 + k * 26, 1010 - 120 - k * 30)
            stroke(line((-14, 0), (14, 0)), "#e8302a", 7, m)
            pop_in(m, t + 0.08 + k * 0.06)
    menu_shot("#eef58a", "#a9c23a", lambda g: P.grass2(g, 0, 60, 1.6), react, "scratch", 0.28)


@shot
def s_r_moss():
    def react(a, t):
        a.pose(t, eyes="squint", mouth="wobble", lean=12, pop=10)
        for k in range(3):
            d = group(None, 560 + k * 60, 620)
            shape(ellipse(0, 0, 12, 20), "#5bab4c", INK, 3, d)
            show(d, T(t))
            key(d, T(t), 560 + k * 60, 620, ease="in")
            key(d, T(t + 0.45), 560 + k * 60, 820 + k * 20)
    menu_shot("#a8f0d8", "#3aa58a", lambda g: P.moss2(g, 0, 0, 1.6), react, "squish", 0.22)


@shot
def s_r_stone():
    def react(a, t):
        a.pose(t, eyes="pin", mouth="grit", arms="hug2", pop=12)
        a.shiver(t + 0.05, 1.08, 2)
        fr = group(None, 620, 520)
        for k in range(8):
            ang = math.radians(k * 45)
            stroke(line((math.cos(ang) * 260, math.sin(ang) * 220), (math.cos(ang) * 320, math.sin(ang) * 270)), "#bfe8ff", 10, fr)
        pop_in(fr, t + 0.05)
    menu_shot("#e3ecf5", "#8fa3ba", lambda g: P.pebble2(g, 0, 0, 1.7), react, "clink", 0.2)


@shot
def s_r_stream():
    S2.full(None, "#bfe8ff")
    shape(rect(-300, 700, 2520, 600), "#5fb6ea", INK, 8)
    for k in range(9):
        x = k * 230
        stroke(smooth([(x, 760), (x + 50, 744), (x + 100, 760)], closed=False), WHITE, 7)
    a = you(960, 1060, 1.5, legs="sit", arms="hug2", eyes="pin", mouth="grit")
    wa = group(None)
    shape(smooth([(-300, 860), (400, 820), (960, 846), (1500, 820), (2300, 860), (2300, 1400), (-300, 1400)]), "#4aa6e0", INK, 8, wa)
    stroke(smooth([(700, 850), (800, 836), (900, 850)], closed=False), WHITE, 7, wa)
    for i in range(10):
        dr = group(None, 960, 860)
        shape(blob(0, 0, 20, seed=i, n=6, jit=0.2), "#bfe8ff", None, 0, dr)
        toss(dr, 0.02, 0.55, (i - 4.5) * 90, 80, 200 + (i % 3) * 60)
        show(dr, T(0.02), T(0.57))
    a.hit(0.02, 20)
    a.shiver(0.2, 0.88, 2)
    sfx(0.0, "splash")
    sfx(0.3, "teeth", -6)


# 35 ------------------------------------------------------------------------------- 57.16  "And in winter, snow."  [shivering]
@shot
def s_winter():
    S2.snowscape(None)
    S2.snowfall(group(None), T(0), T(3.6), n=60, area=(-200, -200, 2120, 1100), speed=260, r=(5, 12), every=3)
    for k in range(7):
        wl = group(None, -400, 200 + k * 120)
        stroke(line((0, 0), (260, 0)), WHITE, 7, wl, alpha=0.8)
        key(wl, T(k * 0.12), -400, 200 + k * 120, ease="lin")
        key(wl, T(k * 0.12 + 0.6), 2300, 220 + k * 120)
    a = you(960, 1010, 1.5, arms="hug2", eyes="pin", mouth="grit")
    snow_head(a)
    a.pose(0.05, lean=-8, pop=0)
    a.shiver(0.1, 1.3, 3)
    sfx(0.05, "whoosh_big", -6)
    sfx(0.3, "teeth", -4)
    hx, hy = hand("offer")
    sb = A.snowball(a.g, hx * 1.5 + 20, hy * 1.5, 0.8)
    show(sb, T(1.34))
    a.pose(1.34, arms="offer", eyes="squint", mouth="wobble", lean=0, pop=8)
    a.shiver(1.5, 2.1, 2)
    ice = P.ice_block(None, 960, 1030, 470, 720)
    pop_in(ice, 2.12, 0.2, 0.7, 1.03)
    a.set(2.12, eyes="blue", mouth="grit")
    sfx(2.08, "freeze")


# 36 ------------------------------------------------------------------------------- 60.76  "Nature's ice-cold wet wipe."
@shot
def s_wet_wipe():
    S2.burst_bg(None, "#ffd6ef", "#ff6fb1")
    P.platter(None, 760, 1000, 1.1)
    sbg = group(None, 760, 1000 - 230 * 1.1 - 90)
    A.snowball(sbg, 0, 0, 1.15)
    pop_in(sbg, 0.0, 0.25, 0.4, 1.12)
    for k, (x, y, r) in enumerate(((560, 520, 34), (980, 470, 26), (900, 700, 20), (620, 740, 18))):
        sp = group(None, x, y)
        A.sparkle4(sp, 0, 0, r, "#ffffff")
        pop_in(sp, 0.5 + 0.12 * k)
    bs = S.burst(None, 420, 300, "NEW!", 0.9, -12, "#ffe066", INK, 96)
    pop_in(bs, 0.55)
    gr = grug(1420, 1030, 0.7, arms="hip|present", eyes="happy", brows="raised", mouth="grin")
    gr.pose(0.04, lean=-4, pop=10)
    talk(gr, 0.0, 2.2, "grin", "smile")
    sfx(0.04, "tada")
    sfx(0.6, "sparkle", -4)
    ice = group(None, -400, 1060)
    you(0, -40, 1.0, parent=ice, arms="offer", eyes="blue", mouth="grit")
    P.ice_block(ice, 0, 0, 330, 500)
    f0, f1 = T(1.3), T(1.7)
    for f in list(range(f0, f1, 2)) + [f1]:
        u = (f - f0) / (f1 - f0)
        key(ice, f, -400 + 660 * u, 1060, rot=0, ease="const")
    key(ice, T(1.7) + 2, 240, 1060, rot=-30, ease="const")
    key(ice, T(1.7) + 4, 220, 1060, rot=-70, ease="const")
    key(ice, T(1.7) + 6, 200, 1060, rot=-90, ease="const")
    motion_streaks(None, 0, 820, 1.3, 1.7, 260, 4, dirx=1)
    sfx(1.3, "zip", -4)
    sfx(1.94, "thump")
    shake_at(1.95, 0.16, 10)
