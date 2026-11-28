"""PILOT 3: Agent Zorp reports to Planet Glorpulon - 'How ancient humans survived without toilet paper', first minute.
Reference-2 rules: clean white / minimal sets, big held poses, reaction close-ups, body-colour tints, meta gags,
audience cutaways, few but well-timed sound effects."""
from .common import *
from videos.tp2 import sec_a as A2, sec_b as B2

END = 79.07


def white(floor=True):
    S2.full(None, WHITE)
    if floor:
        shape(ellipse(960, 1012, 900, 40), "#000000", None, 0, alpha=0.04)


def stars_bg():
    S2.full(None, WHITE)


# 1 ------------------------------------------------------------------------------- 0.00 "Transmission to Planet Glorpulon!"
@shot
def z_open():
    white()
    z = zorp(960, 1010, 0.72, arms="hip|wave", eyes="dot", mouth="grin")
    talk(z, 0.0, 2.4, "grin", "smile")
    z.pose(1.3, ant="zap", eyes="happy", pop=10)
    GL.hud(None)
    gl = GL.glitch_bars(None, 3, 9)
    show(gl, None, T(0.14))
    sfx(0.0, "transmission")


# 2 ------------------------------------------------------------------------------- 2.38 "This is Agent Zorp, reporting from Earth,"
@shot
def z_agent():
    white(False)
    z = zorp_bust(1.35, 480, arms="hip|hip", eyes="dot", mouth="smile")
    talk(z, 0.0, 2.6, "grin", "smile")
    z.pose(0.5, arms="hip|chest", lean=-4, eyes="half", brows="smug", pop=8)
    GL.hud(None)


# 3 ------------------------------------------------------------------------------- 4.98 "in my perfect human disguise."
@shot
def z_disguise():
    white()
    z = zorp(960, 1010, 0.74, arms="hip|hip", eyes="dot", mouth="smile")
    talk(z, 0.0, 2.2, "grin", "smile")
    z.pose(0.16, arms="hip|thumbs", eyes="happy", ant="zap", pop=10)
    for k, (x, y, r) in enumerate(((800, 340, 34), (1130, 330, 28), (1080, 600, 22), (820, 560, 20))):
        sp = group(None, x, y)
        A.sparkle4(sp, 0, 0, r, "#ffd23a")
        pop_in(sp, 0.2 + 0.08 * k)
    sfx(0.2, "sparkle", -2)
    GL.hud(None)


# 4 ------------------------------------------------------------------------------- 7.16 "Nobody suspects a thing." [+ mustache gag]
@shot
def z_nobody():
    white(False)
    shape(rect(-300, 900, 2520, 400), "#eef1f5", None, 0)
    stroke(line((-300, 900), (2220, 900)), "#cfd6df", 8)
    shape(rect(1600, 380, 22, 520), "#5a6272", INK, 6)
    shape(rrect(1560, 340, 100, 60, 14), "#ffe066", INK, 6)
    z = zorp(1250, 1000, 0.7, arms="hip|hip", eyes="half", brows="smug", mouth="smirk")
    talk(z, 0.0, 1.6, "smirk", "smirk", nods=False)
    h = you(-150, 1000, 1.15, costume="modern", arms="down", eyes="dot", mouth="smile", legs="stand")
    h.move(0.0, 0.62, dx=730, hop=12, step=0.14, legs=("run", "stand"))
    h.pose(0.82, eyes="pin", mouth="o", pop=0)
    h.pose(1.0, arms="flail", mouth="scream", pop=12)
    sfx(1.0, "scream_short")
    h.face(1.25, True)
    h.move(1.25, 1.6, dx=-900, hop=16, step=0.1, legs=("run", "stand"))
    motion_streaks(None, 700, 820, 1.25, 1.6, 300, 4, dirx=-1)
    z.nod(1.12, 6)
    # the mustache falls off (inserted pause 9.01-9.61)
    tf = 1.86
    z.set(tf, disguise="nomust", eyes="wide", mouth="o", brows="none")
    m = mustache(None, 1250, 1000 - 590 * 0.7, 0.7)
    show(m, T(tf), T(2.28))
    toss(m, tf, 0.3, 30, 300, 40, spin=40)
    sfx(tf, "rip")
    z.pose(2.2, arms="hip|nose", pop=4)
    z.set(2.28, disguise="flip")
    z.pose(2.42, arms="hip|hip", eyes="half", mouth="smirk", brows="smug", pop=0)


# 5 ------------------------------------------------------------------------------- 9.76 "Today I study the human's most sacred ritual."
@shot
def z_ritual():
    white()
    z = zorp(980, 1010, 0.72, arms="hip|write", eyes="dot", mouth="smile")
    hx, hy = hand_pos("write", 1)
    GL.clipboard2(z.g, hx * 0.72 - 40, hy * 0.72 - 40, 0.8, -10)
    talk(z, 0.0, 3.3, "o", "smile")
    z.pose(1.86, eyes="half", brows="raised", pop=6)
    GL.hud(None)


# 6 ------------------------------------------------------------------------------- 13.08 "The human sits on the White Throne,"
@shot
def z_throne():
    white(False)
    shape(rect(-300, 860, 2520, 400), "#eef1f5", None, 0)
    stroke(line((-300, 860), (2220, 860)), "#cfd6df", 8)
    shape(rect(-300, 300, 2520, 60), "#9fe0d0", None, 0)
    glow = group(None)
    A.holy_glow(glow, 960, 560, 420, "#fff3a6", 16, 0.55)
    show(glow, T(1.26))
    tl, lever = P.toilet2(None, 960, 1000, 1.0)
    a = you(960, 770, 1.3, legs="sit", arms="hold", eyes="dot", mouth="smile")
    ph = group(a.g, 40 * 1.3, -171 * 1.3 - 30)
    shape(rrect(-30, -50, 60, 100, 10), "#2a2d3a", INK, 5, ph)
    shape(rect(-22, -40, 44, 76), "#7ec3f0", None, 0, ph)
    P.bowl_front(None, 960, 1000, 1.0)
    cr = group(None, 960, 380)
    shape(poly([(-60, 30), (-70, -40), (-30, 0), (0, -50), (30, 0), (70, -40), (60, 30)]), "#ffd23a", INK, 7, cr)
    pop_in(cr, 1.26)
    sfx(1.26, "sparkle")


# 7 ------------------------------------------------------------------------------- 15.52 "reaches for the Holy Roll,"
@shot
def z_roll():
    f = frame(2.0, 1150, 600)
    S2.full(f, WHITE)
    shape(rect(-600, 300, 3120, 60), "#9fe0d0", None, 0, f)
    A2.holder(f)
    glow = group(f)
    A.holy_glow(glow, 1180, 600, 260, "#fff3a6", 14, 0.6)
    show(glow, T(0.72))
    P.tube_side(f, 1180, 610, 1.0)
    arm = group(f, 610, 820, rot=-30)
    stroke(line((0, 0), (520, 0)), INK, 10, arm)
    key(arm, T(0.0), rot=-30, ease="const")
    key(arm, T(0.9), rot=-30, ease="out")
    key(arm, T(1.5), rot=-19)


# 8 ------------------------------------------------------------------------------- 17.52 "and... It is empty!"
@shot
def z_empty():
    f = frame(2.0, 1150, 600)
    S2.full(f, WHITE)
    shape(rect(-600, 300, 3120, 60), "#9fe0d0", None, 0, f)
    A2.holder(f)
    tb = P.tube_side(f, 1180, 610, 1.0)
    arm = group(f, 610, 820, rot=-19)
    stroke(line((0, 0), (520, 0)), INK, 10, arm)
    for i, tt in enumerate((0.35, 0.7)):
        key(arm, T(tt), rot=-19, ease="const")
        key(arm, T(tt) + 3, rot=-22, ease="const")
        key(arm, T(tt) + 6, rot=-19, ease="const")
        key(tb, T(tt) + 3, rot=0, ease="const")
        key(tb, T(tt) + 4, rot=(7 if i else -7), ease="const")
        key(tb, T(tt) + 7, rot=0, ease="const")
    cam_punch(1.22, 1.18, cx=1050, cy=560)
    sfx(1.2, "boom")


# 9 ------------------------------------------------------------------------------- 19.82 "Look at his face!"
@shot
def z_face():
    S2.full(None, WHITE)
    shape(rect(-300, 0, 2520, 70), "#9fe0d0", None, 0)
    fx.speed_lines(None, 960, 520, 34, 420, 1500, "#e6edf3", seed=3)
    a = you(960, 1560, 3.2, eyes="pin", mouth="o", arms="down")
    a.pose(0.84, arms="face", mouth="scream", pop=10, tint="pale")
    for k, (x, y) in enumerate(((1250, 330), (1300, 470))):
        sw = A.sweat(None, x, y, 2.4)
        pop_in(sw, 0.3 + k * 0.12)
    cam_punch(0.84, 1.1)


# 10 ------------------------------------------------------------------------------ 21.52 "Pure fear!"  (audience cutaway)
@shot
def z_gasp():
    GL.alien_crowd(None, "gasp")
    cam_punch(0.0, 1.04)
    sfx(0.08, "alien_gasp")


# 11 ------------------------------------------------------------------------------ 23.08 "I have done the math."
@shot
def z_math():
    white()
    GL.alien_board(None, 720, 470, 0.95)
    z = zorp(1520, 1010, 0.66, flip=True, arms="hip|point", eyes="half", brows="smug", mouth="smirk")
    talk(z, 0.0, 1.4, "smirk", "smirk", nods=False)


# 12-18 (reused human-history gags, re-timed) ------------------------------------- 24.52 ... 35.96
z_queue = A2.s_queue
z_pedestal = A2.s_pedestal
z_sliver = A2.s_sliver
z_reach1, z_reach2, z_reach3 = A2.s_reach_cave, A2.s_reach_rome, A2.s_reach_knight
z_nobody_had = A2.s_nobody


# 19 ------------------------------------------------------------------------------ 35.96 "Zero rolls."
@shot
def z_zero():
    white(False)
    z = zorp_bust(1.25, 430, arms="hold|hold", eyes="half", mouth="flat", ant="droop")
    zz = P.tube_end(None, 960, 430 + 680 * 1.25 - 345 * 1.25, 2.0)
    pop_in(zz, 0.0, 0.22, 0.6, 1.06)
    talk(z, 0.0, 0.9, "o", "flat", nods=False)
    sfx(0.05, "sad_trombone")


# 20 ------------------------------------------------------------------------------ 37.36 "And yet, 8 billion of them survived."
@shot
def z_billion():
    world = group(None, 960, 540)
    inner = group(world, -960, -540)
    S2.full(inner, "#bfe3ff")
    shape(circle(960, 520, 900), Grad([(0, "#ffffff", 0.8), (1, "#ffffff", 0.0)], (960, 520), radial=True, r=900), None, 0, inner)
    shape(rect(-300, 900, 2520, 400), "#9fcdf0", INK, 8, inner)
    rnd = random.Random(6)
    back = [("egypt", 300), ("pirate", 560), ("victorian", 820), ("cowboy", 1080), ("roman", 1340)]
    front = [("caveman", 200), ("knight", 470), ("modern", 740), ("roman", 1010), ("victorian", 1280)]
    for row, y, s_ in ((back, 860, 1.0), (front, 1000, 1.1)):
        for c, x in row:
            a = you(x, y, s_, parent=inner, costume=c, arms="down", eyes="dot", mouth="smile")
            a.pose(0.15 + rnd.uniform(0, 0.12), arms=rnd.choice(["wave2", "thumbs", "up"]), eyes="closed", mouth="grin")
    z = zorp(1690, 1060, 0.6, parent=inner, arms="hip|thumbs", eyes="happy", mouth="grin")
    show(z.vis, T(1.4))
    z.pose(1.4, dy=0, pop=14)
    sfx(0.05, "party_horn")
    tf = 1.92
    flash = shape(rect(-300, -300, 2520, 1700), WHITE, None, 0)
    show(flash, T(tf), T(tf + 0.16))
    border = group(None)
    shape(path("M-400,-400 L2320,-400 L2320,1480 L-400,1480 Z M80,60 L1840,60 L1840,900 L80,900 Z"), "#fbfaf6", None, 0, border)
    shape(rect(80, 60, 1760, 840), None, "#d9d3c4", 6, border)
    show(border, T(tf + 0.16))
    key(world, T(tf + 0.15), 960, 540, rot=0, s=1.0, ease="const")
    key(world, T(tf + 0.16), 960, 520, rot=-2.5, s=0.92, ease="const")
    sfx(tf, "shutter")


# 21 ------------------------------------------------------------------------------ 40.36 "How?"
@shot
def z_how():
    white(False)
    z = zorp_bust(1.6, 500, arms="hip|scratch", eyes="spiral", ant="droop", mouth="wobble")
    q = group(None, 1480, 260)
    A.qmark(q, 0, 0, 2.2)
    pop_in(q, 0.05)
    z.tilt(0.06, 10, 0.04)


# 22 ------------------------------------------------------------------------------ 41.10 "There is only one way to find out."
@shot
def z_plan():
    S2.full(None, "#2a1440")
    shape(circle(960, 700, 900), Grad([(0, "#6a2fa0", 0.9), (1, "#2a1440", 0.0)], (960, 700), radial=True, r=900), None, 0)
    z = zorp_bust(1.3, 470, arms="hip|sign", eyes="half", brows="smug", mouth="smirk", ant="zap")
    hx, hy = hand_pos("sign", 1)
    GL.remote(z.g, hx * 1.3, hy * 1.3 - 40, 1.2, 10)
    talk(z, 0.0, 2.6, "teeth", "smirk", nods=False)
    cam(T(1.4) - 1, 960, 540, 1.0, ease="const")
    cam(T(1.4), 960, 480, 1.22, ease="const")
    vignette(0.4)


# 23 ------------------------------------------------------------------------------ 43.66 "Human, hold still." [+ tractor beam]
@shot
def z_beam():
    white(False)
    shape(rect(-300, 900, 2520, 400), "#eef1f5", None, 0)
    stroke(line((-300, 900), (2220, 900)), "#cfd6df", 8)
    u, _ = GL.ufo(None, 960, 170, 0.9)
    key(u, T(0), 960, 170, ease="inout")
    key(u, T(0.6), 960, 160, ease="inout")
    key(u, T(1.2), 960, 172)
    bm = GL.beam(None, 960, 230, 920, 70, 230)
    show(bm, T(0.95), T(2.7))
    a = you(960, 1000, 1.25, arms="down", eyes="dot", mouth="flat")
    a.pose(0.3, eyes="side", mouth="flat", pop=0)
    a.tilt(0.3, -8, 0.04)
    a.pose(0.62, eyes="pin", mouth="o", pop=8)
    a.pose(1.05, arms="flail", legs="float", mouth="scream", pop=10)
    f0, f1 = T(1.1), T(2.55)
    for f in list(range(f0, f1, 2)) + [f1]:
        u_ = (f - f0) / (f1 - f0)
        key(a.g, f, 0, -560 * u_ * u_, rot=25 * math.sin(u_ * 9), ease="const")
        key(a.vis, f, sx=1 - 0.6 * u_, sy=1 - 0.6 * u_, ease="const")
    show(a.vis, None, T(2.56))
    sfx(0.95, "beam")
    fl = shape(rect(-300, -300, 2520, 1700), "#e8ffd0", None, 0)
    show(fl, T(2.6))
    fade(fl, T(2.6), T(3.0), 0.0, 1.0)
    sfx(2.55, "teleport")


# 24 ------------------------------------------------------------------------------ 46.66 "You are now 20,000 years in the past."
@shot
def z_landing():
    S2.snowscape(None)
    bm = GL.beam(None, 1000, -100, 900, 60, 200, col="#e8ffd0")
    show(bm, None, T(0.7))
    a = you(1000, 612, 1.0, arms="flail", legs="float", eyes="spiral", mouth="scream")
    show(a.vis, T(0.05))
    f0, f1 = T(0.05), T(0.5)
    for f in list(range(f0, f1, 2)) + [f1]:
        u = (f - f0) / (f1 - f0)
        key(a.g, f, 0, -700 * (1 - u * u), rot=900 * u, ease="const")
    a.crot = 900
    a.ch.ensure("legs", "run")
    for f in range(T(0.56), T(2.7), 4):
        a.ch.sw["legs"].at(f, "run" if (f // 4) % 2 else "float")
    a.set(0.5, arms="out", eyes="dead")
    mound = group(None, 1000, 900)
    shape(smooth([(-300, 150), (-250, 40), (-160, -24), (-60, -50), (60, -48), (170, -22), (260, 40), (310, 150)]), WHITE, INK, 8, mound)
    shape(smooth([(-170, 0), (-60, -34), (40, -32), (150, 0), (40, -14), (-60, -16)]), "#dceaf6", None, 0, mound)
    show(mound, T(0.5))
    puff(None, 1000, 880, 0.5, n=5, r=56, spread=260, col="#e3eef8", d=0.5)
    shake_at(0.5, 0.2, 12)
    sfx(0.48, "snow_plop")
    GL.hud(None, "LIVE FROM 20,000 YEARS AGO")


# 25-28 (reused Stone Age gags) ---------------------------------------------------- 49.34 ... 53.80
z_level = B2.s_level1
z_paper = B2.s_no_paper
z_plumbing = B2.s_no_plumbing
z_doors = B2.s_no_doors


# 29 ------------------------------------------------------------------------------ 53.80 "Now, the bad news."
@shot
def z_badnews():
    S2.full(None, "#16233f")
    for k in range(12):
        stroke(line((k * 180, 0), (k * 180, 1080)), "#1f3158", 4)
    shape(circle(960, 420, 520), Grad([(0, "#3f6fd1", 0.55), (1, "#3f6fd1", 0.0)], (960, 420), radial=True, r=520), None, 0)
    z = zorp(960, 1060, 0.78, arms="hold|hold", eyes="half", mouth="frown", ant="droop")
    talk(z, 0.0, 1.7, "o", "frown", nods=False)
    P.news_desk(None, 960, 1100, 1.0, title="GLORP NEWS")
    lt, tk = P.lower_third(None, "BREAKING NEWS", "HUMANS STILL HAVE NO TOILET PAPER  +++  ")
    key(lt, T(0.12), -1400, 0, ease="out")
    key(lt, T(0.32), 0, 0)
    key(tk, T(0), 40, 965, ease="lin")
    key(tk, T(1.76), -280, 965)
    sfx(0.0, "news")


z_dig = B2.s_dig


# 31 ------------------------------------------------------------------------------ 59.52 "Used leaves do not fossilize."
@shot
def z_crumble():
    f = frame(1.5, 960, 560)
    P.dig_site(f)
    FY = 1100
    a = you(820, FY, 2.3, costume="explorer", arms="offer", eyes="closed", mouth="grin")
    hx, hy = hand("offer")
    lf = group(a.g, hx * 2.3 + 30, hy * 2.3 - 90)
    P.leaf2(lf, 0, 0, 0.9, -25, base="#9a6a36", light="#b8864a", vein="#6b4a22", stem="#5a3a1a")
    show(lf, None, T(1.36))
    rnd = random.Random(3)
    cx, cy = 820 + hx * 2.3 + 30, FY + hy * 2.3 - 90
    for i in range(18):
        d = group(None, cx + rnd.uniform(-70, 70), cy + rnd.uniform(-110, 110))
        shape(poly([(-10, -8), (12, -6), (6, 10)]), rnd.choice(["#8a5a33", "#a8763f", "#6b4a2a"]), None, 0, d)
        show(d, T(1.36))
        toss(d, 1.36, 0.7, rnd.uniform(-160, 160), rnd.uniform(250, 420), rnd.uniform(40, 120), spin=rnd.uniform(-300, 300))
    puff(None, cx, cy, 1.36, n=4, r=60, spread=140, col="#c9a27a", d=0.6, up=10)
    sfx(1.34, "crumble")
    a.pose(1.4, eyes="pin", mouth="o", arms="down", pop=10)
    a.pose(1.8, eyes="closed", mouth="o", lean=-10, pop=0)
    a.pose(2.06, eyes="closed", mouth="scream", lean=14, pop=16)
    puff(None, 960, 420, 2.06, n=5, r=70, spread=320, col="#dcc0a0", d=0.4, up=0)
    sfx(1.98, "sneeze")
    shake_at(2.06, 0.14, 10)
    a.pose(2.3, eyes="dead", mouth="flat", lean=4, pop=0)


# 32 ------------------------------------------------------------------------------ 61.98 "Very rude of them."
@shot
def z_rude():
    white(False)
    z = zorp_bust(1.45, 480, arms="hip|hip", eyes="half", brows="angry", mouth="frown", ant="droop")
    talk(z, 0.0, 1.4, "teeth", "frown", nods=False)
    for k, sd in enumerate((-1, 1)):
        pf = group(None, 960 + sd * 230 * 1.45, 480 + 680 * 1.45 - 900 * 1.45 - 30)
        shape(blob(0, 0, 40, seed=k + 2, n=7, jit=0.2), "#dfe3ea", None, 0, pf)
        show(pf, T(0.5 + 0.2 * k), T(1.3))
        key(pf, T(0.5 + 0.2 * k), s=0.4, ease="out")
        key(pf, T(1.2), 960 + sd * 260 * 1.45, 20, s=1.3)


# 33 ------------------------------------------------------------------------------ 63.44 "But humans use whatever is nearby."
@shot
def z_grab():
    S2.snowscape(frame(1.6, 960, 700))
    SC = 1.7
    a = you(880, 1080, SC, legs="squat", arms="down", eyes="side", mouth="flat")
    a.place(0, dy=10)
    P.bush(None, 880, 1100, 1.55)
    a.pose(0.35, arms="grab", eyes="side", pop=6)
    gx, gy = hand("grab")
    lx, ly = hand("lift")
    sq_ = P.squirrel(a.g, lx * SC + 30, ly * SC + 40, 1.0, "angry")
    sq_.rotation_euler.z = math.radians(180)
    show(sq_, T(1.0))
    a.pose(1.0, arms="lift", eyes="dot", pop=8)
    sfx(1.04, "squirrel")
    a.pose(1.35, eyes="pin", mouth="scream", pop=10)
    for tt in (1.5, 1.72, 1.94, 2.16):
        key(sq_, T(tt), rot=180, ease="const")
        key(sq_, T(tt) + 3, rot=168, ease="const")
    a.shiver(1.45, 2.52, 2)


z_leaf, z_grass, z_moss, z_stone, z_stream = B2.s_r_leaf, B2.s_r_grass, B2.s_r_moss, B2.s_r_stone, B2.s_r_stream


# 39 ------------------------------------------------------------------------------ 70.50 "and in winter, snow."
@shot
def z_winter():
    S2.snowscape(None)
    S2.snowfall(group(None), T(0), T(1.8), n=50, area=(-200, -200, 2120, 1100), speed=260, r=(5, 12), every=3)
    a = you(960, 1010, 1.5, arms="hug2", eyes="pin", mouth="grit")
    B2.snow_head(a)
    a.shiver(0.05, 0.95, 2)
    a.set(0.4, tint="cold", btint="cold")
    hx, hy = hand("offer")
    sb = A.snowball(a.g, hx * 1.5 + 20, hy * 1.5, 0.8)
    show(sb, T(0.98))
    a.pose(0.98, arms="offer", eyes="squint", mouth="wobble", pop=8)
    a.shiver(1.1, 1.78, 2)
    sfx(0.3, "teeth", -6)


# 40 ------------------------------------------------------------------------------ 72.28 "Earth's ice-cold, bum-bum, wet wipe."
@shot
def z_wipe():
    S2.burst_bg(None, "#ffd6ef", "#ff6fb1")
    P.platter(None, 700, 1000, 1.1)
    sbg = group(None, 700, 1000 - 230 * 1.1 - 90)
    A.snowball(sbg, 0, 0, 1.15)
    pop_in(sbg, 0.0, 0.25, 0.4, 1.12)
    for k, (x, y, r) in enumerate(((500, 520, 34), (920, 470, 26), (840, 700, 20), (560, 740, 18))):
        sp = group(None, x, y)
        A.sparkle4(sp, 0, 0, r, "#ffffff")
        pop_in(sp, 2.08 + 0.06 * k)
    z = zorp(1400, 1030, 0.74, arms="hip|present", eyes="happy", mouth="grin")
    talk(z, 0.0, 2.9, "grin", "smile")
    tg = 1.22
    gl1 = GL.glitch_bars(None, 5, 8)
    gl2 = GL.glitch_bars(None, 9, 8)
    sw = switch("off")
    sw.add("off", group(None))
    sw.add("a", gl1)
    sw.add("b", gl2)
    for k, f in enumerate(range(T(tg), T(tg + 0.55), 2)):
        sw.at(f, "a" if k % 2 == 0 else "b")
    sw.at(T(tg + 0.55), "off")
    z.set(tg, ant="zap", eyes="spiral")
    z.set(tg + 0.56, ant="up", eyes="happy")
    sfx(tg - 0.02, "glitch")
    sfx(2.08, "tada")


# 41 ------------------------------------------------------------------------------ 75.22 "The human has turned blue."
@shot
def z_blue():
    S2.full(None, "#eef6fd")
    shape(rect(-300, 900, 2520, 400), WHITE, None, 0)
    stroke(line((-300, 900), (2220, 900)), "#cfdde9", 8)
    a = you(960, 1010, 1.5, arms="offer", eyes="blue", mouth="grit")
    a.set(0.0, tint="cold", btint="cold")
    hx, hy = hand("offer")
    A.snowball(a.g, hx * 1.5 + 20, hy * 1.5, 0.8)
    P.ice_block(None, 960, 1030, 470, 720)
    ic = group(None, 1060, 330)
    shape(poly([(-10, 0), (10, 0), (0, 50)]), "#d8f3ff", INK, 3, ic)
    key(ic, T(0.6), 1060, 330, ease="in")
    key(ic, T(1.2), 1060, 1000)
    show(ic, T(0.6), T(1.2))


# 42 ------------------------------------------------------------------------------ 77.24 "Fascinating. Five stars."
@shot
def z_stars():
    white(False)
    z = zorp_bust(1.3, 500, arms="hip|hip", eyes="dot", mouth="smile")
    talk(z, 0.0, 1.9, "o", "smile")
    z.pose(0.1, eyes="half", brows="raised", pop=4)
    z.pose(0.88, arms="hip|thumbs", eyes="happy", mouth="grin", ant="zap", pop=10)
    for k in range(5):
        st = GL.star(None, 380 + k * 290, 140, 70)
        pop_in(st, 0.9 + 0.08 * k)
        sfx(0.9 + 0.08 * k, "pop", -4)
    crowd = GL.alien_crowd(None, "cheer")
    show(crowd, T(1.42))
    sfx(1.42, "alien_cheer")


CUTS = [
    (0.00, z_open), (2.38, z_agent), (4.98, z_disguise), (7.16, z_nobody), (9.76, z_ritual), (13.08, z_throne),
    (15.52, z_roll), (17.52, z_empty), (19.82, z_face), (21.52, z_gasp), (23.08, z_math), (24.52, z_queue),
    (27.74, z_pedestal), (29.06, z_sliver), (30.60, z_reach1), (31.88, z_reach2), (33.16, z_reach3), (34.44, z_nobody_had),
    (35.96, z_zero), (37.36, z_billion), (40.36, z_how), (41.10, z_plan), (43.66, z_beam), (46.66, z_landing),
    (49.34, z_level), (50.94, z_paper), (51.84, z_plumbing), (52.72, z_doors), (53.80, z_badnews), (55.56, z_dig),
    (59.52, z_crumble), (61.98, z_rude), (63.44, z_grab), (65.96, z_leaf), (66.68, z_grass), (67.38, z_moss),
    (68.16, z_stone), (69.20, z_stream), (70.50, z_winter), (72.28, z_wipe), (75.22, z_blue), (77.24, z_stars),
]
SHOTS = [(t, CUTS[i + 1][0] if i + 1 < len(CUTS) else END, fn) for i, (t, fn) in enumerate(CUTS)]
