"""LEVEL 1 Stone Age, 0:33-1:03: landing face-first, no paper / plumbing / doors, the bad news, the empty
evidence bag, the crumbling leaf, the squirrel, the wiping menu and the ice-cold wet wipe."""
from .common import *
from doggo import props2 as P


def snow_head(a):
    """a little cap of snow on the stickman's head (child of the head, so it follows nods)"""
    h = a.ch.head
    shape(smooth([(-70, -130), (-30, -170), (20, -168), (66, -134), (30, -146), (0, -136), (-36, -146)]), WHITE, INK, 6, h)


# 21 ------------------------------------------------------------------------------- 33.26  "Welcome to my neighborhood,"
@shot
def s_landing():
    S2.snowscape(None)
    S2.snowfall(group(None), T(0), T(1.8), n=30, area=(-100, -200, 2020, 860))
    pt = S2.sky_portal(None, 1000, 170, 0.2)
    pop_in(pt, 0.0, 0.25, 0.2, 1.2)
    key(pt, T(0), rot=0, ease="lin")
    key(pt, T(1.76), rot=-500)
    key(pt, T(0.9), sx=1.0, sy=1.0, ease="in")
    key(pt, T(1.2), sx=0.01, sy=0.01)
    s_ = 1.0
    a = you(1000, 612, s_, arms="flail", legs="float", eyes="spiral", mouth="scream")
    show(a.vis, T(0.12))
    key(a.g, T(0.12), 0, 170 - 612 - 120, rot=0, ease="in")
    key(a.g, T(0.55), 0, 0, rot=900)
    a.crot = 900
    for f in range(T(0.6), T(1.76), 3):
        a.ch.sw["legs"].at(f, "run" if (f // 3) % 2 else "float")
    a.ch.ensure("legs", "run")
    a.set(0.55, arms="out", eyes="dead")
    mound = group(None, 1000, 900)
    shape(smooth([(-260, 20), (-170, -30), (-60, -52), (60, -50), (180, -26), (270, 20), (0, 36)]), WHITE, INK, 8, mound)
    show(mound, T(0.55))
    puff(None, 1000, 880, 0.55, n=9, r=50, spread=240, col=WHITE, d=0.5)
    shake_at(0.55, 0.25, 12)
    sfx(0.1, "slide_down", -2)
    sfx(0.55, "snow_plop")
    gr = grug(1760, 1010, 0.62, arms="hip|wave", eyes="happy", mouth="grin", flip=True)
    gr.move(0.5, 1.2, dx=-330, hop=10, step=0.12)
    talk(gr, 0.0, 1.76, "grin", "smile")
    gr.pose(1.25, arms="hip|present", eyes="dot", sq=0.05)
    vignette(0.15)


# 22 ------------------------------------------------------------------------------- 35.02  "20,000 years ago."
@shot
def s_level1():
    S2.snowscape(frame(1.25, 960, 420))
    shape(rect(-300, -300, 2520, 1700), "#0e2236", None, 0, alpha=0.45)
    s1 = P.slab(None, 960, 290, 760, 200, 1.0, -2, seed=21)
    P.carved(s1, "LEVEL 1", 0, 4, 150)
    drop_in(s1, 0.0, 700, 0.13, 0.08)
    s2 = P.slab(None, 960, 540, 1180, 210, 1.0, 1.5, seed=22)
    P.carved(s2, "THE STONE AGE", 0, 6, 150, "#7a1f2b")
    drop_in(s2, 0.28, 700, 0.13, 0.08)
    for tt in (0.13, 0.41):
        shake_at(tt, 0.18, 12)
        sfx(tt - 0.02, "stone_thud")
    tag = group(None, 960, 760, rot=-3)
    shape(rrect(-300, -52, 600, 104, 50), "#ffe066", INK, 8, tag)
    text("20,000 YEARS AGO", 0, 0, 62, FONT_TITLE, INK, parent=tag)
    pop_in(tag, 0.72)
    sfx(0.72, "pop")


# 23 ------------------------------------------------------------------------------- 36.80  "No paper,"
@shot
def s_no_paper():
    S2.cave_wall(None)
    P.rock_niche(None, 1150, 560, 1.15)
    a = you(1150 - 215 * 1.4, 560 + 245 * 1.4, 1.4, arms="pat", eyes="dot", mouth="flat")
    snow_head(a)
    b, wings = P.bat(None, 1150, 560, 0.3)
    show(b, T(0.2))
    key(b, T(0.2), 1150, 560, s=0.3, ease="out")
    key(b, T(0.6), 900, 300, s=1.3, ease="in")
    key(b, T(0.94), 300, -200, s=2.4)
    P.frames_switch(wings, T(0.2), T(0.94), 2)
    sfx(0.18, "bat")
    a.pose(0.24, arms="flail", eyes="pin", mouth="scream", lean=-16, dx=-60, sq=0.12)
    a.shiver(0.4, 0.94, 3)


# 24 ------------------------------------------------------------------------------- 37.74  "no plumbing,"
@shot
def s_no_plumbing():
    S2.snowscape(frame(1.7, 420, 620))
    sx_, top = 1010, 20
    sn, head = P.hanging_snake(None, sx_, top, 470, 1.0)
    shape(smooth([(-300, -300), (2220, -300), (2220, 90), (1500, 130), (1100, 100), (700, 140), (200, 104), (-300, 130)]),
          "#7d7f90", INK, 10)
    a = you(sx_ - 8 * 1.3, 945, 1.3, arms="pull", eyes="dot", mouth="smile")
    a.place(0, dx=0, dy=0)
    snow_head(a)
    for k, tt in enumerate((0.06, 0.28)):
        key(sn, T(tt), sx_, top, ease="out")
        key(sn, T(tt + 0.08), sx_, top + 36, ease="ease")
        key(sn, T(tt + 0.18), sx_, top)
        a.pose(tt + 0.08, dy=30, sq=0.06)
        a.pose(tt + 0.18, dy=0, sq=0.04)
    sfx(0.1, "lever", -6)
    key(head, T(0.45), 0, -80, ease="out")
    key(head, T(0.62), -150, 330, ease="ease")
    key(head, T(1.06), -160, 340)
    wiggle(head, 0.62, 1.06, 6, 3)
    sfx(0.55, "hiss")
    a.pose(0.66, eyes="pin", mouth="o", sq=0.1)
    a.shiver(0.75, 1.06, 3)


# 25 ------------------------------------------------------------------------------- 38.80  "no doors."
@shot
def s_no_doors():
    S2.snowscape(None)
    door, panel = P.lone_door(None, 1150, 900, 1.0)
    a = you(860, 1000, 1.35, arms="knock", eyes="dot", mouth="smile")
    snow_head(a)
    for tt in (0.08, 0.26):
        a.pose(tt, lean=4, sq=0.03)
        sfx(tt, "knock")
    a.pose(0.36, lean=0, sq=0.02)
    key(panel, T(0.5), rot=0, ease="in")
    key(panel, T(0.74), rot=90, ease="out")
    key(panel, T(0.8), rot=86, ease="ease")
    key(panel, T(0.86), rot=90)
    puff(None, 1520, 900, 0.74, n=9, r=48, spread=260, col=WHITE, d=0.45)
    shake_at(0.74, 0.22, 12)
    sfx(0.72, "door_fall")
    a.pose(0.96, arms="shrug", eyes="dot", mouth="flat", sq=0.06)
    a.tilt(0.96, 6)


# 26 ------------------------------------------------------------------------------- 40.04  "Now, the bad news."
@shot
def s_bad_news():
    S2.full(None, "#16233f")
    for k in range(12):
        stroke(line((k * 180, 0), (k * 180, 1080)), "#1f3158", 4)
    for k in range(6):
        stroke(line((0, k * 180), (1920, k * 180)), "#1f3158", 4)
    shape(circle(960, 420, 520), Grad([(0, "#3f6fd1", 0.55), (1, "#3f6fd1", 0.0)], (960, 420), radial=True, r=520), None, 0)
    gr = grug(960, 1090 + 30, 0.92, arms="hold|hold", eyes="half", brows="worried", mouth="flat")
    talk(gr, 0.1, 1.6, "o", "flat")
    P.news_desk(None, 960, 1100, 1.0)
    for k in range(5):
        A.leaf(None, 760 + k * 6, 770 - k * 10, 0.9, -80 + k * 4)
    lt, tk = P.lower_third(None)
    key(lt, T(0.12), -1400, 0, ease="out")
    key(lt, T(0.36), 0, 0)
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
    wiggle(a.ch.arms, 0.1, 1.8, 5, 3)
    wiggle(br, 0.1, 1.8, 14, 3)
    for k in range(4):
        puff(None, 1100 + k * 30, 900, 0.2 + k * 0.4, n=4, r=26, spread=80, col="#c9a27a", d=0.4, seed=k)
    sfx(0.2, "brush")
    sfx(1.0, "brush", -2)
    lx, ly = hand("lift")
    bag = P.evidence_bag(a.g, lx * 1.25, ly * 1.25 - 70, 0.95)
    show(bag, T(1.86))
    a.pose(1.86, legs="stand", arms="lift", eyes="closed", mouth="grin", dy=-10, sq=0.12)
    a.pose(2.6, eyes="side", mouth="flat", sq=0.04)
    a.pose(3.1, arms="shrug", eyes="dot", mouth="frown", sq=0.08)
    show(bag, T(1.86), T(3.1))
    sfx(2.9, "crickets", -2)
    drift(3.84, 1.0, 1.05, 960, 600)


# 28 ------------------------------------------------------------------------------- 45.50  "Funny thing, used leaves don't fossilize very well."
@shot
def s_crumble():
    f = frame(1.5, 960, 560)
    P.dig_site(f)
    FY = 1100
    a = you(820, FY, 2.3, costume="explorer", arms="offer", eyes="closed", mouth="grin")
    hx, hy = hand("offer")
    lf = group(a.g, hx * 2.3, hy * 2.3 - 40)
    A.leaf(lf, 0, 0, 1.6, -30)
    shape(blob(10, 10, 60, seed=3), "#8a5a33", None, 0, lf, alpha=0.25)
    sp = group(None, 1260, 300)
    A.sparkle4(sp, 0, 0, 40, "#ffd23a")
    pop_in(sp, 0.1)
    show(sp, T(0.1), T(1.48))
    sfx(0.1, "sparkle", -4)
    show(lf, None, T(1.48))
    rnd = random.Random(3)
    for i in range(16):
        d = group(None, 820 + hx * 2.3 + rnd.uniform(-60, 60), FY + hy * 2.3 - 40 + rnd.uniform(-60, 60))
        shape(poly([(-10, -8), (12, -6), (6, 10)]), rnd.choice(["#8a5a33", "#a8763f", "#6b4a2a"]), INK, 3, d)
        show(d, T(1.48))
        toss(d, 1.48, 0.7, rnd.uniform(-160, 160), rnd.uniform(250, 420), rnd.uniform(40, 120), spin=rnd.uniform(-300, 300))
    sfx(1.46, "crumble")
    a.pose(1.5, eyes="pin", mouth="o", arms="down", sq=0.08)
    cloud = group(None, 1140, 300)
    shape(blob(0, 0, 90, seed=8), "#c9a27a", None, 0, cloud, alpha=0.6)
    show(cloud, T(1.9), T(2.9))
    key(cloud, T(1.9), 1180, 640, s=0.4, ease="out")
    key(cloud, T(2.2), 900, 390, s=1.4)
    a.pose(2.15, eyes="closed", mouth="o", lean=-10, sq=0.1)
    a.pose(2.45, eyes="closed", mouth="scream", lean=14, sq=0.18)
    sfx(2.36, "sneeze")
    shake_at(2.45, 0.2, 10)
    a.pose(2.85, eyes="dead", mouth="flat", lean=4, sq=0.04)


# 29 ------------------------------------------------------------------------------- 48.74  "...people used whatever was nearby."
@shot
def s_grab():
    S2.snowscape(frame(1.25, 1060, 640))
    a = you(1000, 1040, 1.35, legs="squat", arms="down", eyes="dot", mouth="flat")
    a.place(0, dy=20)
    P.bush(None, 1000, 1060, 1.2)
    a.pose(0.2, eyes="side", sq=0.04)
    a.face(0.75, True)
    a.face(1.2, False)
    a.pose(1.72, arms="grab", eyes="side", sq=0.05)
    gx, gy = hand("grab")
    ox, oy = hand("offer")
    pc = P.pinecone(a.g, ox * 1.35 + 10, oy * 1.35 - 30, 1.0, 20)
    show(pc, T(2.12), T(2.5))
    sfx(2.1, "rustle")
    a.pose(2.12, arms="offer", eyes="squint", sq=0.05)
    pc2 = P.pinecone(None, 1000 + ox * 1.35 + 10, 1080 + oy * 1.35 - 30, 1.0, 20)
    show(pc2, T(2.5))
    toss(pc2, 2.5, 0.5, 500, 300, 220, spin=500)
    sfx(2.5, "whoosh", -4)
    a.pose(2.62, arms="grab", eyes="side", sq=0.05)
    lx, ly = hand("lift")
    sq_ = P.squirrel(a.g, gx * 1.35, gy * 1.35 + 60, 0.9, "angry")
    show(sq_, T(3.0))
    a.pose(3.0, arms="lift", eyes="dot", sq=0.05)
    key(sq_, T(3.0), gx * 1.35, gy * 1.35 + 60, rot=0, ease="out")
    key(sq_, T(3.12), lx * 1.35, ly * 1.35, rot=180)
    wiggle(sq_, 3.14, 4.16, 14, 2)
    sfx(3.08, "squirrel")
    a.pose(3.3, eyes="pin", mouth="scream", sq=0.1)
    a.shiver(3.4, 4.16, 4)


# 30-34 ---------------------------------------------------------------------------- 52.90  "Leaves, grass, moss, smooth stones, water from a stream."
def menu_shot(c1, c2, prop, react, s_snd, t_react=0.28):
    bg = S2.burst_bg(None, c1, c2)
    key(bg, T(0), rot=0, ease="lin")
    key(bg, T(1.1), rot=12)
    a = you(900, 1010, 1.55, arms="offer", eyes="dot", mouth="smile")
    hx, hy = hand("offer")
    pg = group(a.g, hx * 1.55 + 40, hy * 1.55 - 20)
    prop(pg)
    pop_in(pg, 0.0, 0.2, 0.4, 1.15)
    react(a, pg, t_react)
    sfx(t_react, s_snd)
    return a


@shot
def s_r_leaf():
    def react(a, pg, t):
        a.pose(t, arms="thumbs", eyes="closed", mouth="grin", sq=0.08)
        show(pg, None, T(t))
    a = menu_shot("#c8f08a", "#5fbf4a", lambda g: A.leaf(g, 0, 0, 1.4, -20), react, "pop", 0.32)
    sfx(0.02, "rustle")


@shot
def s_r_grass():
    def react(a, pg, t):
        a.pose(t, arms="scratch", eyes="squint", mouth="grit", lean=-6, sq=0.08)
        show(pg, None, T(t))
        a.shiver(t + 0.05, 0.82, 5, every=2, rot=3)
    menu_shot("#eef58a", "#a9c23a", lambda g: A.grass(g, 0, 40, 1.6), react, "scratch", 0.28)


@shot
def s_r_moss():
    def react(a, pg, t):
        a.pose(t, eyes="squint", mouth="wobble", lean=-12, sq=0.1)
        for k in range(3):
            d = group(pg, -20 + k * 24, 40)
            shape(ellipse(0, 0, 8, 14), "#5bab4c", INK, 3, d)
            show(d, T(t))
            key(d, T(t), -20 + k * 24, 40, ease="in")
            key(d, T(t + 0.45), -20 + k * 24, 180 + k * 20)
    menu_shot("#a8f0d8", "#3aa58a", lambda g: A.moss(g, 0, 0, 1.4), react, "squish", 0.22)


@shot
def s_r_stone():
    def react(a, pg, t):
        a.pose(t, eyes="pin", mouth="grit", arms="hug2", sq=0.12)
        show(pg, None, T(t))
        a.shiver(t + 0.05, 1.08, 3, every=2)
        fr = group(None, 900, 640)
        for k in range(6):
            ang = math.radians(k * 60)
            stroke(line((math.cos(ang) * 230, math.sin(ang) * 230), (math.cos(ang) * 290, math.sin(ang) * 290)), "#bfe8ff", 9, fr)
        pop_in(fr, t + 0.05)
    menu_shot("#e3ecf5", "#8fa3ba", lambda g: A.pebble(g, 0, 0, 1.3), react, "clink", 0.2)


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
        shape(ellipse(0, 0, 16, 24), "#bfe8ff", INK, 5, dr)
        toss(dr, 0.02, 0.55, (i - 4.5) * 90, 80, 200 + (i % 3) * 60)
        show(dr, T(0.02), T(0.57))
    a.hit(0.02, 0.25)
    a.shiver(0.2, 0.88, 4, every=2)
    sfx(0.0, "splash")
    sfx(0.3, "teeth", -6)


# 35 ------------------------------------------------------------------------------- 57.16  "And in winter, snow."  [shivering]
@shot
def s_winter():
    S2.snowscape(None)
    S2.snowfall(group(None), T(0), T(3.6), n=70, area=(-200, -200, 2120, 1100), speed=260, r=(5, 12))
    for k in range(7):
        wl = group(None, -400, 200 + k * 120)
        stroke(line((0, 0), (260, 0)), WHITE, 7, wl, alpha=0.8)
        key(wl, T(k * 0.12), -400, 200 + k * 120, ease="lin")
        key(wl, T(k * 0.12 + 0.6), 2300, 220 + k * 120)
    a = you(960, 1010, 1.5, arms="hug2", eyes="pin", mouth="grit")
    snow_head(a)
    a.pose(0.05, lean=-8, sq=0.08)
    a.shiver(0.1, 1.3, 4, every=2, rot=2)
    sfx(0.05, "whoosh_big", -6)
    sfx(0.3, "teeth", -4)
    hx, hy = hand("offer")
    sb = A.snowball(a.g, hx * 1.5 + 20, hy * 1.5, 0.8)
    show(sb, T(1.34))
    a.pose(1.34, arms="offer", eyes="squint", mouth="wobble", lean=0, sq=0.08)
    a.shiver(1.5, 2.1, 3, every=2)
    ice = P.ice_block(None, 960, 1030, 470, 720)
    pop_in(ice, 2.12, 0.22, 0.6, 1.04)
    a.set(2.12, eyes="blue", mouth="grit")
    sfx(2.08, "freeze")
    drift(3.6, 1.0, 1.07, 960, 560)


# 36 ------------------------------------------------------------------------------- 60.76  "Nature's ice-cold wet wipe."
@shot
def s_wet_wipe():
    bg = S2.burst_bg(None, "#ffd6ef", "#ff6fb1")
    key(bg, T(0), rot=0, ease="lin")
    key(bg, T(2.3), rot=14)
    pl = P.platter(None, 760, 1000, 1.1)
    sbg = group(None, 760, 1000 - 230 * 1.1 - 90)
    sb = A.snowball(sbg, 0, 0, 1.15)
    pop_in(sbg, 0.0, 0.25, 0.4, 1.12)
    key(sbg, T(0.3), rot=0, ease="lin")
    key(sbg, T(2.24), rot=40)
    for k, (x, y, r) in enumerate(((560, 520, 34), (980, 470, 26), (900, 700, 20), (620, 740, 18))):
        sp = group(None, x, y)
        A.sparkle4(sp, 0, 0, r, "#ffffff")
        pop_in(sp, 0.5 + 0.12 * k)
    bs = S.burst(None, 420, 300, "NEW!", 0.9, -12, "#ffe066", INK, 96)
    pop_in(bs, 0.55)
    gr = grug(1420, 1030, 0.7, arms="hip|present", eyes="happy", brows="raised", mouth="grin")
    gr.pose(0.04, arms="hip|present", lean=-4, sq=0.08)
    talk(gr, 0.0, 2.2, "grin", "smile")
    sfx(0.04, "tada")
    sfx(0.6, "sparkle", -4)
    ice = group(None, -400, 1060)
    ia = you(0, -40, 1.0, parent=ice, arms="offer", eyes="blue", mouth="grit")
    P.ice_block(ice, 0, 0, 330, 500)
    key(ice, T(1.3), -400, 1060, rot=0, ease="out")
    key(ice, T(1.7), 260, 1060, rot=0, ease="in")
    key(ice, T(1.9), 200, 1060, rot=-88, ease="out")
    sfx(1.3, "zip", -4)
    sfx(1.88, "thump")
    shake_at(1.9, 0.18, 10)
