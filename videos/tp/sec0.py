"""Cold open + LEVEL 1 (Stone Age)  0:00 - 1:21"""
from .common import *


def stone_tablet(parent, x, y, txt, s=1.0, rot=0):
    g = group(parent, x, y, rot=rot, s=s)
    shape(smooth([(-200, -140), (-150, -170), (150, -176), (206, -130), (196, 140), (140, 170), (-160, 166), (-210, 120)]),
          "#a9adb8", INK, 12, g)
    shape(smooth([(-170, -120), (160, -126), (150, -60), (-160, -70)]), "#bfc3cd", None, 0, g)
    text(txt, 0, 0, 120, FONT_TITLE, "#4a4d57", parent=g)
    stroke(smooth([(120, -150), (100, -100), (130, -70)], closed=False), "#6b6f7b", 6, g)
    return g


def bathroom_base(holder_state="empty"):
    S.bathroom()
    A.toilet(None, 900, 1000, 1.0)
    h = A.tp_holder(None, 1340, 470, 1.0, holder_state)
    return h


# ------------------------------------------------------------------ cold open
def s_toilet_reach():
    h = bathroom_base("empty")
    st = you(870, 640 + 130, 1.3, legs="sit", arms="reach", eyes="dot", mouth="smile")
    st.set(0.45, eyes="wide", mouth="scream", arms="face")
    st.set(1.4, eyes="tiny", mouth="wobble")
    for ob in h.children:
        if ob.name.startswith("roll"):
            spin(ob, 0, 0.5, 540)
    b = S.burst(None, 560, 260, "OH NO!", 1.0, -8, "#ff5a4a", WHITE, 110)
    pop(b, 0.45)
    shake(T(0.45), T(1.1), 14)


def s_empty_roll():
    S.bathroom()
    g = A.tp_holder(None, 960, 300, 3.2, "empty")
    st = you(260, 1250, 2.4, eyes="tiny", mouth="o", arms="face")
    drift(1.0, 1.12, 960, 520, 3.4)
    stp = A.stamp(None, 980, 760, "EMPTY!", 1.4, -10, "#e8302a", 90)
    pop(stp, wt("empty") if wt("empty") > 0.3 else 1.9, d=0.15, k=1.6, ease="out")
    for (x_, y_) in ((360, 470), (390, 600)):
        sw = A.sweat(None, x_, y_, 1.6)
        pop(sw, 1.0)
    st.set(2.2, mouth="wobble")


def s_grug_intro():
    S.bathroom()
    A.toilet(None, 420, 1000, 0.9)
    st = you(400, 640 + 115 + 36, 1.15, legs="sit", arms="face", eyes="wide", mouth="o")
    pr = A.portal_ring(None, 1350, 1010, 0.9)
    gr = grug(1350, 1030, 0.68, arms="hip|wave", eyes="dot", mouth="grin")
    slide(gr.root, 0.0, 0, 500, 0.4)
    talk(gr, 0, 9)
    tag = S.label_tag("GRUG  (caveman)", 1350, 260, size=56, fill="#ffe2b8")
    pop(tag, wt("Grug") if wt("Grug") > 0.5 else 1.8)
    gr.set(wt("caveman", 1.0), arms="hip|thumbs")
    st.set(2.5, eyes="dot", mouth="flat", arms="hips")


def s_grug_news():
    S.bathroom()
    gr = grug_bust(1200, 1.0, arms="hip|sign", eyes="wide", brows="raised", mouth="grin")
    hx, hy = hand_pos("sign", 1)
    tab = stone_tablet(gr.root, hx + 40, hy - 260, "NEWS", 1.1, 6)
    pop(tab, 0.1)
    talk(gr, 0, 3)
    st = you(420, 1000, 1.2, eyes="wide", mouth="o", arms="down")
    punch(0.1, 1000, 520, 1.0, 1.05)


def _icon_fire(g, x, y, s=0.35):
    A.flame(g, x, y, s)


def s_timeline():
    shape(rect(-300, -300, 2520, 1700), "#fff8e8")
    tl = A.timeline_bar(None, 960, 640, 1700)
    title_lines(["300,000 YEARS", "OF HUMANS"], 0.15, 150, 110)
    icons = []
    g1 = group(None, 260, 560); Caveman(g1, 0, 0, 0.18, arms="rest"); icons.append(g1)
    g2 = group(None, 620, 560); A.flame(g2, 0, 0, 0.45); icons.append(g2)
    g3 = group(None, 980, 560); shape(poly([(-110, 0), (110, 0), (0, -150)]), "#e8c46a", INK, 9, g3); icons.append(g3)
    g4 = group(None, 1340, 560); A.column(g4, 0, 0, 220, 0.6); icons.append(g4)
    g5 = group(None, 1700, 560); shape(rrect(-90, -110, 180, 110, 20), "#5b8def", INK, 9, g5)
    for k in (-50, 50):
        shape(circle(k, 0, 30), INK, None, 0, g5)
    icons.append(g5)
    pop_seq(icons, 0.5, 0.35)
    text("300,000 years ago", 110, 740, 64, FONT_HAND, INK, align="LEFT")
    text("today", 1810, 740, 64, FONT_HAND, INK, align="RIGHT")
    gr = grug(960, 1070, 0.36, arms="hip|point", eyes="dot", mouth="grin")
    talk(gr, 0, 3.0)


def s_tp_sliver():
    shape(rect(-300, -300, 2520, 1700), "#fff8e8")
    tl = A.timeline_bar(None, 960, 640, 1700)
    text("today", 1810, 740, 64, FONT_HAND, INK, align="RIGHT")
    cam(T(0), 960, 540, 1.0, ease="inout")
    cam(T(1.0), 1700, 600, 3.0)
    sl = group(None, 1803, 606)
    A.tp_roll(sl, 0, 0, 0.14)
    pop(sl, 1.0)
    mg = A.magnifier(None, 1803, 632, 0.42, 0)
    pop(mg, 1.1)
    lab = group(None, 1640, 520)
    text("TOILET PAPER ROLL:", 0, 0, 30, FONT_TITLE, WHITE, INK, 2.8, lab)
    pop(lab, 1.2)
    lab2 = group(None, 1640, 568)
    text("135 YEARS", 0, 0, 40, FONT_TITLE, "#e8302a", INK, 3.0, lab2)
    pop(lab2, 1.5)


def s_pct999():
    shape(rect(-300, -300, 2520, 1700), "#fff8e8")
    pie = group(None, 620, 560)
    shape(circle(0, 0, 330), "#9aa3ad", INK, 12, pie)
    shape(poly([(0, 0), (0, -330), (16, -330)]), "#e8302a", INK, 4, pie)
    tl = text("99.9%", 1300, 420, 230, FONT_TITLE, "#e8302a", INK, 16)
    pop(tl, 0.2)
    txt = text("of human history:", 1300, 610, 84, FONT_HAND, INK)
    pop(txt, 0.6)
    nr = group(None, 1300, 790)
    A.tp_roll(nr, 0, 70, 0.7)
    S.xmark(nr, 0, -10, 120)
    pop(nr, wt("nobody") if wt("nobody") > 0.5 else 2.8)
    pop(pie, 0.0)
    gr = grug(1780, 1060, 0.38, arms="hip|point", flip=True, eyes="dot", mouth="smile")
    talk(gr, 0, 5)


def s_zero_rolls():
    S.meadow()
    zero = text("0 ROLLS", 960, 170, 150, FONT_TITLE, WHITE, INK, 13)
    pop(zero, 0.0)
    crowd = [
        Person(None, 260, 1040, 0.5, outfit="toga", color="#f7f3ea", color2="#c43a3a", hat="laurel", hair="short", arms="wave|up", mouth="grin"),
        Person(None, 560, 1040, 0.5, outfit="chiton", color="#bfe3ff", color2="#f2c230", hair="curly", beard="long", beard_col="#d9d2c3",
               hair_col="#d9d2c3", arms="up", mouth="grin"),
        Caveman(None, 900, 1050, 0.55, arms="up", eyes="happy", mouth="grin"),
        Person(None, 1240, 1040, 0.5, outfit="robe", color="#3a6bd9", color2="#f2c230", hat="scholar", hair="none", arms="wave|rest", mouth="smile"),
        Person(None, 1560, 1040, 0.5, outfit="armor", color="#c43a3a", color2=WHITE, hat="helmet", arms="up", mouth="grin"),
        Person(None, 1820, 1040, 0.5, outfit="overalls", color="#e8e2d0", hat="straw", hair="short", beard="stubble", arms="wave|hip", mouth="grin"),
    ]
    for i, p in enumerate(crowd):
        pop(p.root, 1.0 + i * 0.12)
        hop(p.root, 1.6 + (i % 3) * 0.2, 30, 0.35)
    for i in range(8):
        sp = A.sparkle4(None, 150 + i * 230, 330 + (i % 2) * 60, 24)
        pop(sp, 1.2 + i * 0.08)


def s_title_q():
    S.bathroom(dark=True)
    dim(0.35)
    g = title_lines(["HOW DID ANCIENT HUMANS", "SURVIVE WITHOUT", "TOILET PAPER?"], 0.0, 300, 120,
                    fills=[WHITE, WHITE, "#ffe066"])
    r = A.tp_roll(None, 960, 1000, 1.0, "empty")
    pop(r, 0.3)
    q = A.qmark(None, 1110, 760, 1.3, "#ffe066", 12)
    pop(q, 0.6)


def s_lets_find():
    S.bathroom()
    A.toilet(None, 520, 1000, 0.9)
    st = you(500, 640 + 115 + 36, 1.15, legs="sit", arms="hips", eyes="worried", mouth="wobble")
    gr = grug_bust(1380, 1.05, arms="club", eyes="half", brows="smug", mouth="grin")
    talk(gr, 0, 2.3, open_="grin", closed="smirk")
    sp = A.sparkle4(None, 1260, 360, 30)
    pop(sp, 0.9)
    drift(1.0, 1.05, 960, 540, 2.3)


def s_portal():
    S.vortex()
    st = you(960, 760, 1.2, legs="sit", arms="up", eyes="spiral", mouth="scream")
    A.toilet(st.root, 0, 230, 0.75)
    key(st.root, T(0), 960, 640, s=1.2, rot=0, ease="in")
    key(st.root, T(2.4), 960, 560, s=0.05, rot=900)
    lines = fx.speed_lines(None, 960, 540, 34, 420, 1500, WHITE, seed=6)
    for i in range(6):
        b = group(None, 960 + math.cos(i) * 520, 540 + math.sin(i) * 300)
        A.tp_roll(b, 0, 0, 0.35, "empty", rot=i * 40)
        key(b, T(0), rot=0, ease="lin")
        key(b, T(2.5), 960, 540, rot=600)
    txt = text("INTO THE TIME HOLE!", 960, 960, 90, FONT_TITLE, "#ffe066", INK, 8)
    pop(txt, 0.4)


# ------------------------------------------------------------------ LEVEL 1
def s_l1_card():
    S.ice_age()
    st = group(None, 1100, 600, rot=172)
    Stickman(st, 0, 0, 1.1, legs="wide", arms="up", eyes="dead", mouth="o")
    key(st, T(0), 1100, -500, rot=150, ease="in")
    key(st, T(0.45), 1100, 600, rot=172, ease="const")
    sn = group(None, 1100, 860)
    shape(smooth([(-260, 40), (-200, -40), (-60, -90), (80, -80), (220, -30), (270, 40)]), WHITE, INK, 8, sn)
    pf = fx.particles(None, 1100, 800, 18, 220, WHITE, (8, 16), seed=3)
    show(pf, T(0.45), T(1.0))
    shake(T(0.45), T(0.85), 16)
    card = S.level_card(1, "THE STONE AGE")
    pop(card, 0.2)
    yr = S.label_tag("20,000 YEARS AGO", 960, 980, size=60, fill="#ffe2b8")
    pop(yr, wt("20,000") if wt("20,000") > 0.5 else 1.6)


def s_no_paper():
    S.ice_age()
    gr = grug(1500, 1040, 0.66, arms="hip|present", eyes="dot", mouth="grin")
    talk(gr, 0, 3.3)
    items = []
    ts = [wt("paper"), wt("plumbing"), wt("doors")]
    for i, (lab, fn) in enumerate((("PAPER", lambda g: A.paper_sheet(g, 0, 0, 150, 190, -6, lines=4)),
                                   ("PLUMBING", lambda g: (stroke(poly([(-90, 60), (-90, -40), (90, -40), (90, -90)], closed=False), INK,
                                                                  58, g), stroke(poly([(-90, 60), (-90, -40), (90, -40), (90, -90)], closed=False),
                                                                                 "#9aa3ad", 40, g))),
                                   ("DOORS", lambda g: (shape(rrect(-80, -120, 160, 240, 10), "#b07a45", INK, 9, g),
                                                        shape(circle(50, 10, 12), GOLD_c(), INK, 4, g))))):
        g = group(None, 300 + i * 330, 460)
        shape(circle(0, 0, 150), WHITE, INK, 9, g)
        fn(g)
        text(lab, 0, 210, 52, FONT_TITLE, WHITE, INK, 5, g)
        pop(g, ts[i])
        x_ = S.xmark(None, 300 + i * 330, 460, 120)
        pop(x_, ts[i] + 0.35, d=0.12, k=1.6, ease="out")


def GOLD_c():
    return "#f2c230"


def s_bad_news():
    S.ice_age()
    gr = grug_bust(1250, 1.0, arms="hip|sign", eyes="dot", brows="worried", mouth="flat")
    hx, hy = hand_pos("sign", 1)
    sg = A.sign(gr.root, hx, hy + 240, "BAD NEWS", 1.0, 4, col="#ffd0c8", tcol="#c43a3a", size=70)
    talk(gr, 0, 1.6, open_="open", closed="flat")
    st = you(400, 1000, 1.2, eyes="worried", mouth="wobble", arms="down")


def s_no_evidence():
    shape(rect(-300, -300, 2520, 1700), Grad([(0, "#a9d8f5"), (1, "#eef8ff")], (0, 0), (0, 300)))
    layers = [("#8a6a4a", 300), ("#a5805a", 470), ("#c49a6a", 640), ("#d9b07a", 810), ("#b98653", 980)]
    for col, y in layers:
        shape(smooth([(-300, y), (400, y - 20), (1000, y + 15), (1600, y - 10), (2300, y), (2300, 1400, "k"), (-300, 1400, "k")]), col, INK, 6)
    rnd = random.Random(2)
    for k in range(40):
        shape(blob(rnd.uniform(0, 1920), rnd.uniform(340, 1060), rnd.uniform(6, 14), seed=k), "#7a5a3a", None, 0, alpha=0.6)
    for (bx, by, rot) in ((300, 900, 20), (1500, 760, -40)):
        from doggo.hosts import bone
        bone(None, (bx - 50, by), (bx + 50, by + rot), r=14, w=18, lw=6)
    shape(path("M760,300 L760,640 L1160,640 L1160,300 Z"), "#5a4030", INK, 8)
    pr = Person(None, 960, 640, 0.42, outfit="tweed", color="#8a6a3a", color2=WHITE, hat="straw", hair="short", beard="goatee",
                arms="hold|scratch", eyes="side", brows="worried", mouth="flat")
    A.brush(pr.root, *hand_pos("hold", -1), 1.4, rot=-40)
    lab = S.label_tag("STONE AGE BUTT-WIPES FOUND:  0", 960, 120, size=60, fill="#fff8e8")
    pop(lab, 0.6)
    q = A.qmark(None, 1180, 420, 0.9, "#ffe066", 15)
    pop(q, 1.6)


def s_fossil():
    S.interior(wall="#efe4cf", band="#c9b28f", floor="#8f7653", key=False)
    shape(rect(660, 640, 600, 300), WHITE, INK, 9)
    shape(rect(700, 240, 520, 400), "#dff4ff", INK, 9, alpha=0.45)
    shape(rect(700, 240, 520, 400), None, INK, 9)
    stroke(line((730, 270), (800, 340)), WHITE, 10, alpha=0.8)
    rnd = random.Random(1)
    for k in range(12):
        shape(circle(960 + rnd.uniform(-60, 60), 625 - rnd.uniform(0, 12), rnd.uniform(3, 7)), "#b9a27a", None, 0)
    shape(rrect(760, 700, 400, 120, 10), "#d8b65a", INK, 6)
    text("FOSSILIZED", 960, 735, 40, FONT_SANS, INK)
    text("BUTT LEAF", 960, 785, 46, FONT_TITLE, INK)
    gr = grug(1560, 1060, 0.6, arms="shrug", eyes="dot", brows="raised", mouth="smirk")
    talk(gr, 0, 3.3, open_="open", closed="smirk")
    q = A.qmark(None, 960, 430, 1.0, "#ffe066")
    pop(q, 1.2)
    st = you(330, 1040, 1.1, eyes="side", mouth="flat", arms="cross")


def s_guesses():
    S.meadow(stream_y=900)
    st = you(700, 980, 1.2, eyes="side", mouth="flat", arms="down")
    st.set(1.2, eyes="dot")
    st.set(2.4, eyes="side")
    gr = grug(1480, 1050, 0.64, arms="hip|point", flip=True, eyes="dot", mouth="grin")
    talk(gr, 0, 4.2)
    for i, (x_, y_) in enumerate(((560, 420), (700, 360), (860, 420))):
        q = A.qmark(None, x_, y_, 0.6, "#ffe066", (i - 1) * 15)
        pop(q, 0.8 + i * 0.4)


def s_menu():
    S.cave_inside()
    items = [("Leaves", "free", lambda g: A.leaf(g, -320, 0, 0.26, 30)),
             ("Grass", "free", lambda g: A.grass(g, -320, 34, 1.2)),
             ("Moss", "1 shell", lambda g: A.moss(g, -320, 0, 0.42)),
             ("Smooth stones", "2 shells", lambda g: A.pebble(g, -320, 0, 0.6)),
             ("Stream water", "free", lambda g: (shape(smooth([(-320, -44, "k"), (-292, 0), (-300, 24), (-340, 24), (-348, 0)]), "#7fd0f5",
                                                       INK, 6, g)))]
    board, rows = S.menu_board(items, None, 960, 540, 0.82, "STONE AGE MENU")
    for r, w in zip(rows, ("Leaves", "grass", "moss", "smooth", "water")):
        pop(r, wt(w), k=0.3)
    gr = grug(1640, 1060, 0.55, arms="hip|present", flip=True, eyes="dot", mouth="grin")
    talk(gr, 0, 4.3)


def s_snow():
    S.ice_age(cave=False)
    st = you(760, 990, 1.4, eyes="worried", mouth="grit", arms="shiver")
    jiggle(st.root, 0, 3.6, 5, 2)
    sb = A.snowball(None, 760, 800, 0.8)
    jiggle(sb, 0, 3.6, 5, 2, seed=4)
    for k in range(3):
        icy = A.sparkle4(None, 600 + k * 160, 520 + (k % 2) * 50, 18, "#bfe8ff")
        pop(icy, 1.0 + k * 0.3)
    gr = grug(1520, 1050, 0.64, arms="hip|present", flip=True, eyes="happy", mouth="grin")
    talk(gr, 0, 3.6)
    txt = text("brrr!", 560, 320, 130, FONT_TITLE, "#bfe8ff", INK, 9, rot=-10)
    pop(txt, 1.6)


def s_wet_wipe():
    shape(rect(-300, -300, 2520, 1700), Grad([(0, "#2b6cd9"), (1, "#7fd0f5")], (960, 300), radial=True, r=1200))
    A.holy_glow(None, 960, 540, 300, "#e6f6ff", 16, 0.6)
    shape(rect(760, 700, 400, 260), "#f4f6f9", INK, 9)
    shape(ellipse(960, 700, 200, 40), WHITE, INK, 9)
    sb = A.snowball(None, 960, 590, 1.3)
    bob(sb, T(0), T(2.3), 10, 1.2)
    t1 = text("NATURE'S", 960, 130, 90, FONT_TITLE, WHITE, INK, 8)
    t2 = text("WET WIPE™", 960, 240, 130, FONT_TITLE, "#bfe8ff", INK, 11)
    pop(t1, 0.0)
    pop(t2, 0.15)
    b = S.burst(None, 1500, 760, "ICE COLD!", 0.9, 10, "#ffffff", "#2b6cd9", 80)
    pop(b, 0.9)
    b2 = S.burst(None, 420, 780, "100% NATURAL", 0.75, -10, "#ffe066", INK, 70)
    pop(b2, 1.3)


def s_right_leaf():
    S.stage()
    for i, (x_, kind) in enumerate(((560, "mullein"), (1360, "nettle"))):
        A.podium(None, x_, 900, 1.0, 1 if i == 0 else 2, 300)
        lf = A.leaf(None, x_, 470, 0.9, -8 + i * 16, kind, face={"eyes": "dot", "mouth": "smile"} if i == 0 else
                    {"eyes": "half", "brows": "angry", "mouth": "smirk"})
        pop(lf, 0.2 + i * 0.3)
        q = S.label_tag("LEAF A" if i == 0 else "LEAF B", x_, 180, size=56)
        pop(q, 0.3 + i * 0.3)
    gr = grug(960, 1060, 0.55, arms="present|present", eyes="dot", mouth="grin")
    talk(gr, 0, 2.3)


def s_mullein():
    S.meadow()
    p = photo("mullein", 640, 470, 860, caption="MULLEIN", t=0.0)
    lf = A.leaf(None, 1440, 520, 1.15, 12, "mullein", face={"eyes": "happy", "mouth": "smile"})
    pop(lf, 0.5)
    for k, txt in enumerate(("big", "soft", "fuzzy")):
        tg = S.label_tag(txt, 1640, 300 + k * 150, size=56, fill="#e4f5d6")
        pop(tg, wt(txt) if wt(txt) > 0.1 else 0.8 + k * 0.4)


def s_cowboy():
    S.desert()
    lf = A.leaf(None, 960, 620, 1.3, 0, "mullein", face={"eyes": "half", "brows": "smug", "mouth": "smirk"})
    A.cowboy_hat(lf, 0, -190, 1.1, -8)
    shape(smooth([(-60, 10), (-20, 0), (0, 10), (20, 0), (60, 10), (30, 26), (0, 18), (-30, 26)]), "#5a3a22", INK, 4, lf)
    t = title_lines(["COWBOY", "TOILET PAPER"], 0.2, 110, 120)
    tw = group(None, 1600, 900)
    for k in range(3):
        shape(circle(k * 50 - 50, 0, 30), "#c9a26b", INK, 6, tw)
    key(tw, T(0), 2200, 900, rot=0, ease="lin")
    key(tw, T(2.3), 1200, 900, rot=-720)


def s_nettle():
    S.meadow()
    lf = A.leaf(None, 1250, 560, 1.3, 10, "nettle", face={"eyes": "half", "brows": "angry", "mouth": "grin"})
    jiggle(lf, 0.8, 1.8, 3)
    st = you(620, 1000, 1.3, eyes="dot", mouth="smile", arms="reach")
    st.set(1.2, eyes="wide", mouth="o")
    lab = S.label_tag("STINGING NETTLE", 1250, 140, size=56, fill="#ffd0c8")
    pop(lab, 0.3)


def s_burn():
    S.meadow()
    fx.speed_lines(None, 960, 540, 30, 500, 1500, "#ff5a4a", seed=8)
    st = you(1000, 980, 1.45, legs="run", arms="flail", eyes="spiral", mouth="scream")
    for r, c in ((120, "#ff3b1e"), (86, "#ff7a1e"), (50, "#ffd23a")):
        shape(circle(0, 0, r), c, INK, 6, group(st.root, -70, -120))
    for k in range(3):
        A.flame(st.root, -120 - k * 40, -80 + k * 20, 0.35 + k * 0.05, -70)
    jiggle(st.root, 0, 4.9, 8, 2)
    key(st.root, T(0), 300, 980, ease="lin")
    key(st.root, T(4.9), 1700, 980)
    b = S.burst(None, 600, 230, "AAAAAA!", 1.0, -8, "#ff5a4a", WHITE, 100)
    pop(b, 0.3)
    p = photo("nettle", 1520, 330, 520, caption="stinging hair, zoomed in", t=wt("remember") if wt("remember") > 0.5 else 1.8)


def s_grug_remembers():
    S.cave_inside()
    vignette(0.6)
    gr = grug_bust(1300, 1.05, arms="hip|chest", eyes="wide", brows="worried", mouth="wobble")
    talk(gr, 0, 2.0, open_="open", closed="wobble")
    fb = group(None, 560, 420)
    shape(circle(0, 0, 260), "#f1dcb0", INK, 9, fb)
    A.leaf(fb, 0, 0, 0.9, 20, "nettle", face={"eyes": "half", "brows": "angry", "mouth": "grin"})
    for k, (x_, y_, r) in enumerate(((240, 230, 40), (290, 300, 26), (330, 350, 16))):
        shape(circle(x_, y_, r), "#f1dcb0", INK, 7, fb)
    pop(fb, 0.2)
    tear = A.sweat(None, 1250, 700, 1.4)
    pop(tear, 1.0)


def s_rate1():
    S.cave_inside()
    gr = grug(470, 1050, 0.66, arms="hip|chest", eyes="half", brows="worried", mouth="frown")
    talk(gr, 0, 2.0, open_="open", closed="frown")
    meter([("COMFORT", 4), ("DANGER", "leaf roulette")], 0.15, 1300, 560, 0.95)
