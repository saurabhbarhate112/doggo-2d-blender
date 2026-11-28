"""Why Humans Say "I'm Fine" When They're Not - Agent Zorp, ~1:56.
Clean white stages, rich colours, boiled (gently wobbling) characters, held poses, reaction cutaways, value visuals."""
from .common import *

END = 116.6


# ------------------------------------------------------------------------------------------------ cold open
@shot
def f_open():
    stage()
    z = zorp(960, 1010, 0.86, arms="hip|wave", eyes="sparkle", mouth="grin")
    talk(z, 0.0, 2.4)
    z.pose(1.3, eyes="happy", pop=10)
    GL.hud(None)
    gl = GL.glitch_bars(None, 3, 9)
    show(gl, None, T(0.14))
    sfx(0.0, "transmission")


@shot
def f_report():
    stage(floor=False)
    z = zbust(1.35, 545, arms="hip|thumbs", eyes="dot", mouth="smile")
    talk(z, 0.0, 1.5)
    z.pose(0.5, eyes="happy", brows="raised", pop=8)
    GL.hud(None)


@shot
def f_decode():
    stage()
    shape(rect(-300, 820, 2520, 60), "#c98a4a", INK, 8)
    j = Z.jar(None, 640, 830, 1.05)
    z = zorp(1340, 1010, 0.82, flip=True, arms="hip|point", eyes="half", brows="smug", mouth="smirk")
    talk(z, 0.0, 3.6, "o", "smirk", nods=False)
    z.pose(2.4, eyes="wide", brows="raised", pop=6)
    for tt in (2.5, 2.7):
        key(j, T(tt), rot=0, ease="const")
        key(j, T(tt) + 2, rot=3, ease="const")
        key(j, T(tt) + 4, rot=0, ease="const")
    GL.hud(None)


# ------------------------------------------------------------------------------------------------ the house on fire
def fire_set():
    stage()
    GL.house(None, 560, 1000, 1.25)
    fg, fa, fb = GL.flames(None, 560, 1000 - 470 * 1.25 + 60, 1.4)
    S2.flicker(fa, fb, T(0), T(6), 3)


@shot
def f_fire():
    fire_set()
    a = guy(700, 1010, 1.55, eyes="dot", mouth="smile")
    c, claw = Z.crab(None, 860, 1010, 0.7, flip=True)
    pop_in(c, 0.4)
    for tt in (1.0, 1.5):
        key(claw, T(tt), rot=0, ease="const")
        key(claw, T(tt) + 2, rot=20, ease="const")
        key(claw, T(tt) + 5, rot=0, ease="const")
    sfx(0.05, "fire_burst")
    sfx(1.0, "crab_snip")


@shot
def f_ask():
    fire_set()
    a = guy(640, 1010, 1.4, eyes="dot", mouth="smile")
    Z.crab(None, 800, 1010, 0.6, flip=True)
    z = zorp(1400, 1010, 0.8, flip=True, arms="hip|out", eyes="dot", mouth="smile")
    hx, hy = zhand(z, "out", 1)
    Z.mic(z.g, -hx - 20, hy - 60, 0.9, -40)
    talk(z, 0.0, 2.0, "o", "smile")


@shot
def f_imfine():
    fire_set()
    a = guy(800, 1240, 2.4, arms="down", eyes="dot", mouth="smile")
    a.pose(0.35, arms="thumbs", eyes="closed", mouth="grin", pop=12)
    bubble(560, 180, "I'M FINE :)", 0.45, tail=(1, 1), size=80)
    for k in range(8):
        a.ch.sw["eyes"].at(T(1.1) + 2 * k, "squint" if k % 2 == 0 else "closed")


@shot
def f_gasp1():
    GL.alien_crowd(None, "gasp")
    cam_punch(0.0, 1.04)
    sfx(0.05, "alien_gasp")


# ------------------------------------------------------------------------------------------------ the survey
@shot
def f_survey():
    stage(floor=False)
    rnd = random.Random(2)
    for k in range(120):
        x, y = 260 + (k % 20) * 72, 200 + (k // 20) * 110
        Z.head_dot(None, x + rnd.uniform(-6, 6), y, 26, True, rnd.choice([WHITE, "#ffe8f2", "#e8f6ff", "#fff6d8"]))
    shape(rrect(560, 860, 800, 130, 30), YELLOW, INK, 8)
    t = text("2,000 HUMANS SURVEYED", 960, 925, 70, FONT_TITLE, INK)
    pop_in(t, 0.3)
    sfx(0.3, "pop", -4)


@shot
def f_week():
    stage(floor=False)
    cal, slots = Z.calendar(None, 960, 560, 0.95)
    st = t0()
    t14 = wt("14")
    for k, (sx, sy) in enumerate(slots):
        b = Z.mini_bubble(None, 960 + sx * 0.95, 560 + sy * 0.95, 0.95)
        pop_in(b, 0.15 + k * (t14 + 0.6 - 0.15) / 14)
        if k % 2 == 0:
            sfx(0.15 + k * (t14 + 0.6 - 0.15) / 14, "pop", -10)
    big = text("x14 A WEEK", 960, 960, 90, FONT_TITLE, PINK, INK, 9)
    pop_in(big, t14 + 0.1)


@shot
def f_19():
    stage(floor=False)
    rnd = random.Random(5)
    picks = set(rnd.sample(range(100), 19))
    t19 = 0.8
    for k in range(100):
        x, y = 560 + (k % 10) * 90, 130 + (k // 10) * 84
        Z.head_dot(None, x, y, 32, False, "#e6e9ef")
        if k in picks:
            h = Z.head_dot(None, x, y, 32, True, "#8fe35a")
            pop_in(h, t19 + 0.02 * (k % 10))
        else:
            sc = Z.storm(None, x, y - 46, 0.22, rain=False)
            pop_in(sc, 1.3 + 0.005 * k)
    t = text("19%", 1620, 520, 200, FONT_TITLE, "#5bd36a", INK, 14)
    pop_in(t, t19)
    t2 = text("mean it", 1620, 680, 70, FONT_TITLE, INK)
    pop_in(t2, t19 + 0.1)
    sfx(t19, "ding" if False else "sparkle", -4)


@shot
def f_notfine():
    stage(floor=False)
    z = zbust(1.3, 560, x=1260, arms="hold|hold", eyes="half", brows="smug", mouth="flat")
    talk(z, 0.0, 2.8, "o", "flat", nods=False)
    j1 = Z.jar(None, 560, 980, 1.25, "FINE")
    j2 = Z.jar(None, 560, 980, 1.25, "NOT FINE", back=True)
    show(j1, None, T(1.45))
    show(j2, T(1.45))
    key(j2, T(1.45), rot=-180, ease="out")
    key(j2, T(1.65), rot=0)
    sfx(1.45, "whoosh")


@shot
def f_glitch():
    stage(floor=False)
    tr = Z.translator(None, 960, 500, 1.6)
    ws = [("PLEASE.", wt("please")), ("STOP.", wt("stop")), ("ASKING.", wt("asking"))]
    for i, (wd, tt) in enumerate(ws):
        tx = text(wd, 960 + (i - 1) * 330, 470, 110, FONT_TITLE, "#8fe35a")
        pop_in(tx, tt)
    gl1, gl2 = GL.glitch_bars(None, 5, 8), GL.glitch_bars(None, 9, 8)
    sw = switch("off")
    sw.add("off", group(None))
    sw.add("a", gl1)
    sw.add("b", gl2)
    tg = wt("please") - 0.25
    for k, f in enumerate(range(T(tg), T(tg + 0.5), 2)):
        sw.at(f, "a" if k % 2 == 0 else "b")
    sw.at(T(tg + 0.5), "off")
    sfx(tg, "glitch")


@shot
def f_laugh1():
    GL.alien_crowd(None, "laugh")
    sfx(0.05, "alien_laugh")


@shot
def f_why():
    stage(floor=False)
    z = zbust(1.35, 545, arms="hip|think", eyes="half", brows="raised", mouth="flat")
    talk(z, 0.0, 1.5, "o", "flat", nods=False)
    q = group(None, 1450, 250)
    A.qmark(q, 0, 0, 2.2)
    pop_in(q, 0.4)


# ------------------------------------------------------------------------------------------------ reason 1
@shot
def f_r1():
    g, t, s_ = Z.card(None, "REASON 1", "IT'S A RITUAL", PINK, "#ff9fcd")
    pop_in(t, 0.0, 0.22, 0.4, 1.1)
    pop_in(s_, 0.35)
    sfx(0.0, "boom", -8)


@shot
def f_pass():
    stage()
    a = guy(-150, 1010, 1.3, costume="modern", arms="down", eyes="dot", mouth="smile")
    b = guy(2070, 1010, 1.3, costume="victorian", arms="down", eyes="dot", mouth="smile", flip=True)
    a.move(0.0, 2.4, dx=2300, hop=10, step=0.15, legs=("run", "stand"))
    b.move(0.0, 2.4, dx=-2300, hop=10, step=0.15, legs=("run", "stand"))
    bubble(820, 380, "HOW ARE YOU?", 0.6, tail=(-1, 1), size=56)
    bubble(1100, 300, "FINE!", 1.05, tail=(1, 1), size=60)


@shot
def f_ritual():
    stage(floor=False)
    steps = [("HELLO", PINK), ("HOW ARE YOU?", ORANGE), ("FINE!", TEAL), ("BYE", VIOLET)]
    cx, cy, r = 960, 520, 300
    for i, (lbl, col) in enumerate(steps):
        a = math.radians(-90 + i * 90)
        x, y = cx + math.cos(a) * r * 1.5, cy + math.sin(a) * r
        g = group(None, x, y)
        shape(rrect(-200, -60, 400, 120, 50), col, INK, 8, g)
        text(lbl, 0, 2, 58, FONT_TITLE, WHITE, INK, 5, g)
        pop_in(g, 0.1 + i * 0.35)
        sfx(0.1 + i * 0.35, "pop", -8)
    for i in range(4):
        a = math.radians(-45 + i * 90)
        ar = group(None, cx + math.cos(a) * r * 1.15, cy + math.sin(a) * r * 0.78, rot=math.degrees(a) + 90)
        stroke(smooth([(-60, 10), (0, -6), (60, 10)], closed=False), INK, 10, ar)
        shape(poly([(50, -6), (80, 16), (44, 30)]), INK, None, 0, ar)
        pop_in(ar, 0.3 + i * 0.35)
    t = text("GREETING RITUAL", cx, cy, 70, FONT_TITLE, INK)
    pop_in(t, 1.5)


@shot
def f_dogs():
    stage()
    d1, t1 = Z.dog(None, 700, 1000, 1.1)
    d2, t2 = Z.dog(None, 1240, 1000, 1.1, col="#f2f2f2", spot="#3a3a3a", flip=True)
    for t_ in (t1, t2):
        for k in range(10):
            key(t_, T(0.1 + k * 0.14), rot=(18 if k % 2 else -12), ease="const")


@shot
def f_report_full():
    stage(floor=False)
    z = zbust(1.35, 545, arms="hip|hip", eyes="half", brows="soft", mouth="flat")
    talk(z, 0.0, 1.8, "o", "flat", nods=False)


@shot
def f_cashier():
    stage()
    shape(rect(-300, 300, 2520, 50), TEAL, None, 0)
    Z.register(None, 560, 1000, 1.0)
    c = guy(560, 760, 1.2, costume="modern", arms="down", eyes="dot", mouth="smile")
    bubble(320, 250, "HOW ARE YOU?", 0.15, tail=(1, 1), size=54)
    sfx(0.1, "scanner_beep")
    z = zorp(1050, 1010, 0.72, flip=True, arms="hold|hold", eyes="dot", mouth="grin")
    talk(z, 0.0, 1.2, "grin", "smile")
    sc = Z.scroll_paper(None, 1000, 760, 1.0, 900)
    show(sc, T(1.4))
    key(sc, T(1.4), 1000, 760, s=0.05, ease="out")
    key(sc, T(1.75), 1000, 760, s=1.0)
    sfx(1.35, "paper_unroll")
    z.pose(1.4, arms="present|hip", eyes="sparkle", mouth="laugh", pop=10)
    for k, cos in enumerate(("cowboy", "pirate", "victorian")):
        q = guy(1480 + k * 170, 1010, 1.0, costume=cos, arms="down", eyes="dot", mouth="flat")
        q.pose(2.2 + k * 0.05, eyes="squint", mouth="frown", arms="hips", pop=6)
    sfx(2.2, "crowd_groan")
    c.pose(2.2, eyes="dead", mouth="flat", pop=0)


# ------------------------------------------------------------------------------------------------ reason 2
@shot
def f_r2():
    g, t, s_ = Z.card(None, "REASON 2", "DON'T BE A BURDEN", ORANGE, "#ffc08a")
    pop_in(t, 0.0, 0.22, 0.4, 1.1)
    pop_in(s_, 0.3)
    sfx(0.0, "boom", -8)


@shot
def f_burden():
    stage()
    a = guy(760, 1010, 1.45, arms="hug2", eyes="dot", mouth="smile")
    for k, (x, c) in enumerate(((1300, "roman"), (1520, "modern"))):
        guy(x, 1010, 1.2, costume=c, arms="down", eyes="dot", mouth="smile", flip=True)
    rk = group(None, 560, 700)
    for k, (dx, dy, r) in enumerate(((0, 0, 110), (-90, -120, 80), (80, -150, 70), (10, -250, 60))):
        shape(blob(dx, dy, r, seed=k + 4, n=8, jit=0.15), "#8a8d99", INK, 7, rk)
    pop_in(rk, 0.3)
    a.pose(0.3, lean=-6, mouth="grit", pop=12)
    a.shiver(0.5, 3.0, 2)
    bubble(760, 260, "I'M FINE!", 1.2, tail=(-1, 1), size=60)


@shot
def f_tribe():
    Z.campfire_night(None)
    cf, fa, fb = S2.campfire(None, 960, 900, 1.2)
    S2.flicker(fa, fb, T(0), T(4), 3)
    for k, x in enumerate((420, 640, 1280, 1500)):
        guy(x, 1000, 1.25, costume="caveman", arms="down", eyes="dot", mouth="smile", flip=x > 960)


@shot
def f_problem():
    Z.campfire_night(None)
    cf, fa, fb = S2.campfire(None, 760, 900, 1.0)
    S2.flicker(fa, fb, T(0), T(4), 3)
    tribe = []
    for k, x in enumerate((420, 620, 860, 1060)):
        g = guy(x, 1000, 1.2, costume="caveman", arms="down", eyes="dot", mouth="smile")
        tribe.append(g)
    lone = guy(1560, 1000, 1.25, costume="caveman", arms="down", eyes="dot", mouth="frown")
    lone.set(0.0, tint="sick")
    for g in tribe:
        g.face(0.5, False)
        g.pose(0.5, arms="point", eyes="angry", mouth="frown", pop=6)
    lone.pose(1.2, eyes="worried", mouth="wobble", lean=-6, pop=4)
    lone.shiver(1.3, 2.7, 2)


@shot
def f_whisper():
    stage(floor=False)
    a = guy(1100, 1650, 3.2, arms="down", eyes="dot", mouth="flat")
    b = Z.brain(None, 560, 420, 1.3)
    pop_in(b, 0.1)
    key(b, T(0.6), 560, 420, rot=0, ease="out")
    key(b, T(0.9), 640, 400, rot=12)
    for k in range(3):
        dt = group(None, 820 + k * 40, 420)
        shape(circle(0, 0, 10), INK, None, 0, dt)
        pop_in(dt, 1.0 + k * 0.15)


@shot
def f_smile_nod():
    stage(floor=False)
    a = guy(960, 1650, 3.2, arms="down", eyes="dot", mouth="flat")
    b = Z.brain(None, 960, 120, 0.7)
    for sd in (-1, 1):
        stroke(line((960 + sd * 40, 200), (960 + sd * 120, 500)), "#9aa3b5", 4)
    a.pose(0.0, mouth="grin", eyes="dot", pop=8)
    a.nod(wt("nod"), 10, 0.3)
    bubble(1420, 360, "FINE.", wt("fine", 1.2), tail=(-1, 1), size=80)


# ------------------------------------------------------------------------------------------------ reason 3
@shot
def f_r3():
    g, t, s_ = Z.card(None, "REASON 3", "EVERYONE PRETENDS", TEAL, "#8fe8de")
    pop_in(t, 0.0, 0.22, 0.4, 1.1)
    pop_in(s_, 0.3)
    sfx(0.0, "boom", -8)


def row_of_five(xray_at=None):
    stage()
    people = []
    for k, c in enumerate((None, "modern", "victorian", "cowboy", "roman")):
        x = 360 + k * 300
        g = guy(x, 1010, 1.25, costume=c, arms="thumbs", eyes="closed", mouth="grin")
        people.append((g, x))
    return people


@shot
def f_pretend():
    people = row_of_five()
    t_look = wt("sees")
    for i, (g, x) in enumerate(people):
        g.pose(t_look + 0.05 * i, eyes="side", mouth="smile", pop=0)
        g.face(t_look + 0.05 * i, i >= 3)
        g.face(t_look + 1.3, False)
        g.set(t_look + 1.3, eyes="closed", mouth="grin")


@shot
def f_xray():
    people = row_of_five()
    bar = group(None, -200, 0)
    shape(rect(-30, -300, 60, 1700), "#7cfffa", None, 0, bar, alpha=0.6)
    key(bar, T(0.2), -200, 0, ease="lin")
    key(bar, T(1.2), 2100, 0)
    for i, (g, x) in enumerate(people):
        tt = 0.2 + (x + 200) / 2300
        cl = Z.storm(None, x, 1010 - 200 * 1.25, 0.55)
        pop_in(cl, tt)
    sfx(0.2, "teleport", -6)


@shot
def f_term():
    stage(floor=False)
    t1 = text("PLURALISTIC", 760, 420, 150, FONT_TITLE, VIOLET, INK, 12)
    t2 = text("IGNORANCE", 760, 590, 150, FONT_TITLE, PINK, INK, 12)
    pop_in(t1, 0.1)
    pop_in(t2, 0.4)
    z = zorp(1600, 1010, 0.7, flip=True, arms="hip|point", eyes="half", brows="smug", mouth="smirk")
    talk(z, 0.0, 2.3, "o", "smirk", nods=False)


@shot
def f_liars():
    S2.full(None, "#0f1d33")
    rnd = random.Random(4)
    for k in range(60):
        shape(circle(rnd.uniform(0, 1920), rnd.uniform(0, 1080), rnd.uniform(2, 4)), WHITE, None, 0, alpha=0.8)
    e = Z.earth(None, 960, 560, 1.2)
    pop_in(e, 0.0, 0.25, 0.6, 1.05)
    th = group(None, 1380, 700)
    shape(circle(0, 0, 60), "#5bd36a", INK, 7, th)
    shape(rrect(-14, -110, 28, 70, 14), "#5bd36a", INK, 6, th)
    pop_in(th, 0.6)
    bubble(1400, 220, "I'M FINE!", 1.0, tail=(-1, 1), size=70)
    sfx(1.0, "alien_laugh", -4)


# ------------------------------------------------------------------------------------------------ suppression backfires
@shot
def f_closet():
    stage()
    shape(rrect(1060, 380, 380, 620, 12), "#a86a35", INK, 10)
    door = group(None, 1060, 1000)
    shape(rrect(0, -620, 380, 620, 12), "#c4844a", INK, 9, door)
    shape(circle(330, -300, 14), "#ffd23a", INK, 4, door)
    a = guy(760, 1010, 1.45, arms="pat", eyes="dot", mouth="grit")
    cl = Z.storm(None, 1250, 700, 1.4)
    show(cl, None, T(0.6))
    for tt in (1.2, 1.7, 2.2):
        key(door, T(tt), rot=0, ease="const")
        key(door, T(tt) + 2, rot=-5, ease="const")
        key(door, T(tt) + 5, rot=0, ease="const")
    a.pose(0.6, arms="pat", lean=-8, eyes="squint", pop=10)
    a.shiver(1.2, 2.7, 2)


@shot
def f_bear_sign():
    stage()
    sign = group(None, 560, 520)
    shape(rect(-12, 0, 24, 480), "#a86a35", INK, 7, sign)
    shape(rrect(-330, -200, 660, 260, 20), WHITE, INK, 9, sign)
    text("DON'T THINK OF A", 0, -120, 54, FONT_TITLE, INK, parent=sign)
    text("WHITE BEAR", 0, -30, 90, FONT_TITLE, "#ff4a5a", INK, 6, sign)
    pop_in(sign, 0.1)
    a = guy(1260, 1010, 1.45, arms="down", eyes="dot", mouth="flat")
    a.pose(1.2, eyes="squint", mouth="grit", pop=6)
    tb = group(None, 1500, 330)
    for (dx, dy, r) in ((0, 0, 140), (-120, 60, 40), (-170, 120, 22)):
        shape(circle(dx, dy, r), WHITE, INK, 7, tb)
    Z.polar_bear(tb, 0, 80, 0.38)
    pop_in(tb, wt("white") if wt("white") > 0 else 2.6)


@shot
def f_bear_real():
    stage()
    a = guy(760, 1010, 1.45, arms="down", eyes="squint", mouth="grit")
    tb = group(None, 1000, 330)
    for (dx, dy, r) in ((0, 0, 140), (-120, 60, 40)):
        shape(circle(dx, dy, r), WHITE, INK, 7, tb)
    for k in range(3):
        Z.polar_bear(tb, -60 + k * 60, 80, 0.22)
    br = Z.polar_bear(None, 2200, 1000, 1.0)
    f0, f1 = T(0.2), T(1.0)
    for f in list(range(f0, f1, 2)) + [f1]:
        u = (f - f0) / (f1 - f0)
        key(br, f, 2200 - 1000 * u, 1000 - (12 if (f // 4) % 2 else 0), ease="const")
    a.pose(1.1, eyes="pin", mouth="o", pop=8)
    sfx(1.0, "thump", -6)


@shot
def f_cafe():
    stage()
    shape(rrect(760, 760, 400, 40, 16), "#c4844a", INK, 8)
    shape(rect(940, 800, 40, 210), "#a86a35", INK, 7)
    a = guy(560, 1010, 1.35, arms="down", eyes="closed", mouth="grin")
    b = guy(1360, 1010, 1.35, arms="down", eyes="dot", mouth="smile", flip=True)
    cl = Z.storm(None, 360, 820, 0.7)
    pop_in(cl, 1.0)
    bubble(560, 330, "TOTALLY FINE!", 0.5, tail=(-1, 1), size=54)


@shot
def f_pressure():
    stage()
    a = guy(560, 1010, 1.35, arms="down", eyes="closed", mouth="grin")
    b = guy(1100, 1010, 1.35, arms="down", eyes="dot", mouth="smile", flip=True)
    gg, ndl = Z.gauge(None, 1560, 480, 1.1)
    key(ndl, T(0.3), rot=-60, ease="in")
    key(ndl, T(1.4), rot=55, ease="const")
    for k in range(4):
        key(ndl, T(1.4) + 2 * k, rot=(55 if k % 2 == 0 else 62), ease="const")
    b.set(0.6, tint="hot")
    b.pose(1.0, eyes="wide", mouth="grit", pop=8)
    for sd in (-1, 1):
        pf = group(None, 1100 + sd * 140, 1010 - 330 * 1.35)
        shape(blob(0, 0, 40, seed=3), "#e6e9ef", None, 0, pf)
        show(pf, T(1.4), T(2.2))
        key(pf, T(1.4), s=0.3, ease="out")
        key(pf, T(2.1), 1100 + sd * 200, 1010 - 450 * 1.35, s=1.3)
    sfx(0.3, "pressure_whistle")


@shot
def f_leak():
    stage()
    a = guy(960, 1010, 1.5, arms="down", eyes="closed", mouth="grin")
    cl = Z.storm(None, 960, 300, 1.0)
    pop_in(cl, 0.0)
    pd = group(None, 960, 1010)
    shape(ellipse(0, 0, 200, 26), "#7cc4f5", INK, 6, pd)
    pop_in(pd, 0.6)
    for k in range(6):
        d = group(None, 900 + k * 24, 380)
        shape(path("M0,0 q-12,22 0,30 q12,-8 0,-30 Z"), "#7cc4f5", INK, 3, d)
        show(d, T(0.2 + k * 0.15))
        key(d, T(0.2 + k * 0.15), 900 + k * 24, 380, ease="in")
        key(d, T(0.8 + k * 0.15), 900 + k * 24, 1000)


# ------------------------------------------------------------------------------------------------ the fix
@shot
def f_fix():
    stage(floor=False)
    z = zbust(1.35, 545, arms="hip|think", eyes="dot", brows="raised", mouth="o")
    talk(z, 0.0, 2.0, "o", "smile", nods=False)


@shot
def f_step1():
    g, t, s_ = Z.card(None, "STEP 1", "NAME IT", "#5bd36a", "#a8f0b0")
    pop_in(t, 0.0, 0.22, 0.4, 1.1)
    pop_in(s_, wt("name"))
    sfx(0.0, "boom", -8)


@shot
def f_scan():
    stage()
    Z.scanner(None, 760, 1000, 1.0)
    a = guy(560, 1000 - 170 + 10, 1.0, legs="stand", arms="down", eyes="dot", mouth="flat")
    a.place(0, lean=-90)
    mg, alarm, calm = Z.monitor(None, 1500, 440, 1.0)
    show(calm, T(99))
    for k in range(12):
        key(alarm, T(0.2) + 4 * k, s=(1.0 if k % 2 == 0 else 1.15), ease="const")
    sfx(0.2, "pressure_whistle", -10)


@shot
def f_sad():
    stage()
    Z.scanner(None, 760, 1000, 1.0)
    a = guy(560, 1000 - 170 + 10, 1.0, legs="stand", arms="down", eyes="dot", mouth="flat")
    a.place(0, lean=-90)
    bubble(380, 360, "I FEEL SAD.", 0.0, tail=(1, 1), size=60)
    mg, alarm, calm = Z.monitor(None, 1500, 440, 1.0)
    tc = wt("calmed")
    show(alarm, None, T(tc))
    show(calm, T(tc))
    pop_in(calm, tc)
    sfx(tc, "sparkle", -2)


@shot
def f_step2():
    g, t, s_ = Z.card(None, "STEP 2", "ASK TWICE", BLUE, "#9cc4ff")
    pop_in(t, 0.0, 0.22, 0.4, 1.1)
    pop_in(s_, wt("ask"))
    sfx(0.0, "boom", -8)


@shot
def f_ask1():
    stage()
    a = guy(620, 1010, 1.45, arms="thumbs", eyes="closed", mouth="grin")
    z = zorp(1340, 1010, 0.8, flip=True, arms="hip|hip", eyes="dot", mouth="smile")
    bubble(1300, 270, "HOW ARE YOU?", 0.05, tail=(1, 1), size=54)
    bubble(560, 300, "FINE :)", wt("fine"), tail=(-1, 1), size=64)
    talk(z, 0.0, 2.2, "o", "smile", nods=False)


@shot
def f_ask2():
    stage()
    a = guy(620, 1010, 1.45, arms="thumbs", eyes="closed", mouth="grin")
    z = zorp(1240, 1010, 0.8, flip=True, arms="hip|out", eyes="sparkle", brows="worried", mouth="o")
    z.pose(0.0, lean=-8, pop=8)
    bubble(1300, 250, "NO, REALLY. HOW ARE YOU?", 0.05, tail=(1, 1), size=50)
    talk(z, 0.0, 2.2, "o", "smile", nods=False)
    a.pose(1.3, arms="down", eyes="worried", mouth="wobble", pop=6)
    a.shiver(1.4, 2.2, 2)


@shot
def f_cry():
    stage()
    a = guy(760, 1010, 1.5, arms="face", eyes="closed", mouth="scream")
    for sd in (-1, 1):
        for k in range(6):
            d = group(None, 760 + sd * 50, 1010 - 330 * 1.5)
            shape(path("M0,0 q-14,26 0,34 q14,-8 0,-34 Z"), "#7cc4f5", INK, 3, d)
            toss(d, 0.2 + k * 0.4, 0.6, sd * 320, 420, 160)
            show(d, T(0.2 + k * 0.4), T(0.8 + k * 0.4))
    pd = group(None, 760, 1015)
    shape(ellipse(0, 0, 320, 30), "#7cc4f5", INK, 6, pd)
    grow(pd, 0.3, 3.0, 0.2, 1.0)
    ck, hd = Z.clock(None, 1500, 330, 1.0)
    key(hd, T(0.2), rot=0, ease="lin")
    key(hd, T(3.4), rot=1440)
    z = zorp(1460, 1010, 0.72, flip=True, arms="hip|out", eyes="half", brows="worried", mouth="flat")
    sfx(0.1, "sob")


@shot
def f_hug():
    stage()
    z = zorp(1000, 1010, 0.8, arms="hip|hip", eyes="wide", mouth="o", outfit="both")
    a = guy(820, 1010, 1.45, arms="hug2", eyes="closed", mouth="grin")
    a.place(0, dx=60)
    th = wt("disguise") - 0.1
    z.set(th, outfit="none", eyes="shock")
    hat = group(None, 1000, 1010 - 820 * 0.8)
    shape(rrect(-120, -90, 240, 90, 20), "#6a4f3c", INK, 8, hat)
    shape(rrect(-180, -10, 360, 30, 15), "#6a4f3c", INK, 8, hat)
    shape(rect(-118, -40, 236, 26), "#ff4a6a", INK, 5, hat)
    show(hat, T(th))
    toss(hat, th, 0.7, 260, -500, 300, spin=280)
    gl = group(None, 1000, 1010 - 600 * 0.8)
    for sd in (-1, 1):
        shape(circle(sd * 77, 0, 66), None, "#2a2a3a", 9, gl)
    show(gl, T(th))
    toss(gl, th, 0.7, -260, -300, 260, spin=-300)
    sfx(th, "boing")


@shot
def f_notice():
    stage()
    z = zorp(1000, 1010, 0.8, arms="hip|hip", eyes="sparkle", mouth="smile", outfit="none")
    a = guy(880, 1010, 1.45, arms="hug2", eyes="closed", mouth="grin")
    for k, (x, y) in enumerate(((1200, 300), (760, 320), (1260, 520))):
        h = group(None, x, y)
        shape(path("M0,22 C-50,-10 -22,-46 0,-22 C22,-46 50,-10 0,22 Z"), "#ff5a8a", INK, 5, h)
        pop_in(h, 0.3 + 0.15 * k)


@shot
def f_signoff():
    stage(floor=False)
    z = zbust(1.35, 545, arms="hip|sign", eyes="happy", mouth="grin")
    talk(z, 0.0, 1.9)
    GL.hud(None)


@shot
def f_fine_end():
    stage(floor=False)
    z = zbust(1.4, 560, arms="hip|hip", eyes="dot", mouth="smile")
    talk(z, 0.0, 1.2, "o", "smile", nods=False)
    for k in range(10):
        z.ch.sw["eyes"].at(T(1.3) + 2 * k, "twitch" if k % 2 == 0 else "dot")
    cl = Z.storm(None, 960, 120, 0.8)
    pop_in(cl, 1.9)
    crowd = GL.alien_crowd(None, "cheer")
    show(crowd, T(2.7))
    sfx(2.7, "alien_aww")
    GL.hud(None)


# ------------------------------------------------------------------------------------------------ cut list
_C = [
    (0.0, f_open), (W("agent"), f_report), (W("today"), f_decode), (W("this", 7), f_fire), (W("i", 9.3), f_ask),
    (W("says", 11), f_imfine), (W("says", 11) + 1.6, f_gasp1), (W("a", 13.5), f_survey), (W("found", 13.5) + 0.5, f_week),
    (W("only", 19), f_19), (W("so", 21.5), f_notfine), (W("fine", 24.5), f_glitch), (W("asking") + 0.75, f_laugh1),
    (W("why", 28), f_why), (W("reason", 30), f_r1), (W("how", 31), f_pass), (W("language"), f_ritual), (W("like", 36), f_dogs),
    (W("nobody", 37), f_report_full), (W("i", 39.4), f_cashier), (W("reason", 42.5), f_r2), (W("many", 43.5), f_burden),
    (W("for", 47), f_tribe), (W("being", 50), f_problem), (W("so", 52.5), f_whisper), (W("smile", 54), f_smile_nod),
    (W("reason", 57.5), f_r3), (W("everyone", 58.5), f_pretend), (W("i", 63.3), f_xray), (W("scientists", 65.5), f_term),
    (W("i", 68), f_liars), (W("and", 71), f_closet), (W("in", 73.8), f_bear_sign), (W("thought", 77), f_bear_real),
    (W("in", 79), f_cafe), (W("the", 83), f_pressure), (W("the", 85.3), f_leak), (W("so", 87), f_fix),
    (W("step", 89), f_step1), (W("in", 90.3), f_scan), (W("i", 94.3), f_sad), (W("step", 96.8), f_step2),
    (W("if", 99), f_ask1), (W("no", 101), f_ask2), (W("my", 103.3), f_cry), (W("then", 105.5), f_hug),
    (W("he", 108.9), f_notice), (W("agent", 110.5), f_signoff), (W("i", 112.4), f_fine_end),
]
CUTS = sorted(_C, key=lambda c: c[0])
SHOTS = [(t, CUTS[i + 1][0] if i + 1 < len(CUTS) else END, fn) for i, (t, fn) in enumerate(CUTS)]
