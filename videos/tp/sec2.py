"""LEVEL 4 China + LEVEL 5 Medieval Europe   3:39 - 6:00"""
from .common import *
from .sec1 import bubble, note, medal

SCHOLAR = dict(outfit="robe", color="#3a6bd9", color2="#f2c230", hat="scholar", hair="none", beard="goatee", beard_col="#2a2a2a")
EMPEROR = dict(outfit="robe", color="#f2c230", color2="#c4302a", hat="emperor", hair="none", beard="goatee", beard_col="#2a2a2a")
TRAVELER = dict(outfit="robe", color="#f7f3ea", color2="#3a6bd9", hat="turban", hair="none", beard="full", beard_col="#2a2a2a", skin="tan")
ARCH = dict(outfit="tweed", color="#8a6a3a", color2=WHITE, hat="straw", hair="short", beard="goatee")
HENRY = dict(outfit="doublet", color="#c4302a", color2="#f2c230", hat="tudor", hair="short", hair_col="#c4702a", beard="full",
             beard_col="#c4702a", chubby=True)
GROOM = dict(outfit="doublet", color="#2b4c8c", color2="#e9e2d2", hat="none", hair="short", hair_col="#3a2a1f")


def route(parent, pts, col="#c43a3a", dots=True):
    g = group(parent)
    if dots:
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            n = int(math.hypot(b[0] - a[0], b[1] - a[1]) / 40)
            for k in range(n):
                u = k / max(1, n)
                shape(circle(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, 8), col, None, 0, g)
    return g


def pin(parent, x, y, txt, col="#c43a3a", size=48):
    g = group(parent, x, y)
    shape(smooth([(0, 0, "k"), (-34, -50), (-34, -80), (0, -110), (34, -80), (34, -50)]), col, INK, 7, g)
    shape(circle(0, -76, 14), WHITE, None, 0, g)
    S.label_tag(txt, 0, -170, g, size=size)
    return g


def scope_view(parent, x, y, r=300, gross=False):
    g = group(parent, x, y)
    shape(circle(0, 0, r + 24), "#2a2a33", INK, 9, g)
    shape(circle(0, 0, r), "#e9f7d8" if not gross else "#cfe58a", None, 0, g)
    with clipping(("circle", x, y, r)):
        rnd = random.Random(4)
        for k in range(10):
            shape(circle(x + rnd.uniform(-r, r), y + rnd.uniform(-r, r), rnd.uniform(10, 30)), "#d3eec0", None, 0, alpha=0.7)
    return g


# ------------------------------------------------------------------ LEVEL 4 China
def s_l4_card():
    S.china_palace()
    card = S.level_card(4, "ANCIENT CHINA")
    pop(card, 0.4)
    g = S.burst(None, 960, 620, "2 THINGS", 1.0, -6, "#ffe066", INK, 110)
    pop(g, wt("two") if wt("two") > 0.5 else 3.0)
    gl = A.globe(None, 960, 620, 260)
    show(gl, None, T(0.5))
    key(gl, T(0), rot=0, ease="lin")
    key(gl, T(0.5), rot=-160)


def s_thing1():
    S.desert()
    t = title_lines(["THING 1:", "STICKS"], 0.0, 200, 140)
    hs = A.hygiene_stick(None, 960, 760, 1.2, 70)
    pop(hs, 0.3)


def s_silk_road():
    S.parchment()
    rp = [(1720, 480), (1400, 520), (1100, 470), (800, 520), (480, 480), (200, 430)]
    route(None, rp, "#c43a3a")
    text("CHINA", 1720, 620, 70, FONT_TITLE, INK)
    text("ROME", 200, 560, 70, FONT_TITLE, INK)
    title_lines(["THE SILK ROAD"], 0.0, 120, 100)
    cam_ = A.camel(None, 1500, 520, 0.4, flip=True)
    key(cam_, T(0), 1700, 520, ease="lin")
    key(cam_, T(2.9), 1150, 500)
    p = pin(None, 1260, 480, "2,000-year-old rest stop", size=44)
    pop(p, 0.8)


def s_found_sticks():
    S.desert()
    shape(path("M560,760 L560,960 L1360,960 L1360,760 Z"), "#c4904a", INK, 9)
    a1 = Person(None, 960, 960, 0.6, arms="hip|sign", eyes="wide", brows="raised", mouth="grin", **ARCH)
    hx, hy = hand_pos("sign", 1)
    A.hygiene_stick(a1.root, hx, hy - 120, 0.9, 10)
    A.holy_glow(None, 960 + hx * 0.6, 960 + (hy - 200) * 0.6, 140, "#fff3a6", 10, 0.5)
    lab = S.label_tag("HYGIENE STICKS", 960, 150, size=80, fill="#fff8e8")
    pop(lab, wt("hygiene") if wt("hygiene") > 0.3 else 1.0)


def s_cloth():
    shape(rect(-300, -300, 2520, 1700), "#f6ecd6")
    hs = A.hygiene_stick(None, 960, 640, 1.6, 0)
    for (lab, x_, y_, ax, ay, w) in (("WOOD", 1380, 820, 990, 760, "Wooden"), ("CLOTH", 1380, 360, 1010, 390, "cloth")):
        g = group(None)
        stroke(line((x_ - 150, y_), (ax, ay)), INK, 7, g)
        shape(circle(ax, ay, 12), INK, None, 0, g)
        S.label_tag(lab, x_, y_, g, size=70, fill="#fff8e8")
        pop(g, wt(w) if wt(w) > 0.0 else 0.4)


def s_poop():
    S.desert()
    a1 = Person(None, 620, 1060, 0.66, arms="nose|sign", eyes="squint", brows="worried", mouth="wobble", **ARCH)
    hx, hy = hand_pos("sign", 1)
    A.hygiene_stick(a1.root, hx, hy - 120, 0.9, 10, poop=True)
    b = S.burst(None, 1400, 300, "UGH!", 1.1, 8, "#9ad04a", INK, 140)
    pop(b, wt("Ugh") if wt("Ugh") > 0.5 else 2.6)
    lab = S.label_tag("2,000-YEAR-OLD POOP", 1400, 720, size=64, fill="#e4d2b0")
    pop(lab, wt("poop") if wt("poop") > 0.3 else 1.4)
    jiggle(a1.root, 2.6, 3.8, 4)


def s_parasite():
    S.lab()
    sc = Person(None, 420, 1060, 0.62, outfit="hazmat", color="#f2c230", hat="hazmat", hair="none", arms="hold|rest", eyes="wide",
                mouth="o", blush=False)
    A.tweezers(sc.root, *hand_pos("hold", -1), 1.2, 30)
    A.microscope(None, 760, 900, 0.9)
    v = scope_view(None, 1360, 500, 300)
    pop(v, 0.3)
    for i, (dx, dy, m) in enumerate(((-120, -60, "happy"), (90, -100, "wave"), (0, 110, "smug"))):
        e = A.worm_egg(None, 1360 + dx, 500 + dy, 0.9, (i - 1) * 20, m)
        pop(e, 0.6 + i * 0.25)
    lab = S.label_tag("PARASITE EGGS", 1360, 900, size=60, fill="#fff8e8")
    pop(lab, wt("parasite") if wt("parasite") > 0.3 else 1.6)


def s_far_away():
    S.parchment()
    rs = pin(None, 760, 560, "rest stop", size=44)
    home = group(None, 1580, 600)
    shape(blob(0, 0, 150, seed=2, n=9, jit=0.2), "#8fc4ff", INK, 8, home, alpha=0.8)
    text("parasite's home", 0, 200, 50, FONT_HAND, INK, parent=home)
    A.worm_egg(home, 0, 0, 0.7, 0, "happy")
    pop(home, 0.2)
    ar = stroke(line((900, 520), (1400, 560)), "#c43a3a", 12)
    pop(ar, 0.5)
    t = S.label_tag("1,500 km away!", 1150, 420, size=60, fill="#ffd0c8")
    pop(t, 0.8)


def s_travelers():
    S.desert()
    cm = A.camel(None, 900, 860, 1.0)
    st = you(900, 860 - 300, 0.8, legs="sit", arms="hips", eyes="dot", mouth="smile")
    eg = A.worm_egg(None, 690, 470, 0.7, -10, "wave", suitcase=True, hat=True)
    key(cm, T(0), 700, 860, ease="lin")
    key(cm, T(3.4), 1100, 860)
    key(st.root, T(0), 700, 560, ease="lin")
    key(st.root, T(3.4), 1100, 560)
    key(eg, T(0), 490, 470, ease="lin")
    key(eg, T(3.4), 890, 470)
    lab = S.label_tag("free ride!", 500, 300, size=56, fill="#fff8e8")
    pop(lab, 1.4)
    t = title_lines(["DISEASES TRAVELLED", "THE SILK ROAD"], 0.2, 110, 90)


def s_beautiful():
    shape(rect(-300, -300, 2520, 1700), Grad([(0, "#ffe2f2"), (1, "#d6f0ff")], (0, 0), (0, 1080)))
    for k, c in enumerate(("#ff7a7a", "#ffb35a", "#ffe066", "#7fd07a", "#7ab8ff", "#b48aff")):
        r = 700 - k * 40
        stroke(path(f"M{960-r},900 A{r},{r} 0 0 1 {960+r},900"), c, 40)
    A.microscope(None, 960, 960, 1.3)
    for k in range(6):
        sp = A.sparkle4(None, 600 + k * 150, 380 + (k % 2) * 90, 30)
        pop(sp, 0.2 + k * 0.1)
    t = text("Science is beautiful.", 960, 140, 100, FONT_TITLE, WHITE, INK, 9)
    pop(t, 0.0)


def s_disgusting():
    shape(rect(-300, -300, 2520, 1700), "#cfe58a")
    A.microscope(None, 960, 960, 1.3, gross=True)
    for k in range(5):
        d = shape(smooth([(0, -30, "k"), (16, 0), (0, 16), (-16, 0)]), "#7fa83a", INK, 5, group(None, 820 + k * 70, 560))
    t = text("And disgusting.", 960, 140, 100, FONT_TITLE, "#7fa83a", INK, 9)
    pop(t, 0.0)
    t2 = S.burst(None, 1480, 520, "MOSTLY DISGUSTING", 0.85, 8, "#9ad04a", INK, 80)
    pop(t2, wt("Mostly") if wt("Mostly") > 0.3 else 1.2)
    shake(T(1.2), T(1.6), 8)


def s_invented():
    S.china_palace()
    t = title_lines(["THING 2:", "PAPER"], 0.0, 160, 130)
    shape(rrect(560, 700, 560, 200, 40), "#8a5a32", INK, 10)
    shape(rrect(590, 720, 500, 80, 30), "#bfe3ff", INK, 6)
    w = Person(None, 1350, 1060, 0.55, outfit="tunic", color="#5b8def", color2=WHITE, hair="queue", hair_col="#1d1d24",
               arms="sign|sign", eyes="happy", mouth="grin")
    sh = A.paper_sheet(None, 1350, 520, 300, 260, 0, A.PAPER, 0, False)
    pop(sh, wt("invented") if wt("invented") > 0.3 else 1.6)
    for k in range(3):
        sp = A.sparkle4(None, 1200 + k * 150, 380, 26)
        pop(sp, 1.8 + k * 0.15)


def s_yan():
    S.china_palace()
    shape(rect(300, 820, 900, 60), "#6b4a2f", INK, 9)
    sch = Person(None, 760, 1060, 0.62, arms="hip|write", eyes="closed", mouth="flat", **SCHOLAR)
    A.brush(sch.root, *hand_pos("write", 1), 1.4, 30)
    scr = A.scroll(None, 1020, 700, 0.6, -6, None, vertical_lines=5)
    lab = S.label_tag("YAN ZHITUI, 589 AD", 760, 140, size=64, fill="#fff8e8")
    pop(lab, wt("scholar") if wt("scholar") > 0.3 else 1.4)
    tw = wt("wipe") if wt("wipe") > 1.0 else 4.6
    th = group(None, 1480, 500)
    shape(circle(0, 0, 250), WHITE, INK, 9, th)
    A.paper_sheet(th, 0, 0, 220, 260, 4, A.PAPER, 0, False, "WISE MEN", 40)
    for k, (x_, y_, r) in enumerate(((-250, 230, 34), (-300, 300, 22))):
        shape(circle(x_, y_, r), WHITE, INK, 7, th)
    no = group(th)
    shape(circle(0, 0, 170), None, "#e8302a", 26, no)
    stroke(line((-120, 120), (120, -120)), "#e8302a", 26, no)
    pop(th, tw - 0.6)
    pop(no, tw + 0.4, d=0.15, k=1.5, ease="out")
    sch.set(tw, eyes="wide", brows="raised", mouth="o")
    drift(1.0, 1.05, 960, 540, 7.9)


def s_tells_us():
    S.china_palace()
    gr = grug_bust(1300, 1.0, arms="hip|sign", eyes="half", brows="smug", mouth="smirk")
    hx, hy = hand_pos("sign", 1)
    A.magnifier(gr.root, hx - 40, hy - 40, 1.2, -20)
    talk(gr, 0, 3.1, open_="open", closed="smirk")
    A.paper_sheet(None, 560, 560, 420, 300, 4, A.PAPER, 4, False)
    st = A.stamp(None, 560, 560, "CASE CLOSED", 1.1, -10, "#e8302a", 90)
    pop(st, 1.4, d=0.12, k=1.6, ease="out")


def s_court():
    S.china_palace()
    rnd = random.Random(3)
    stacks = []
    for k in range(9):
        x_ = 160 + k * 200
        h = rnd.uniform(220, 520)
        g = group(None, x_, 820)
        for j in range(int(h / 24)):
            shape(rect(-80 + rnd.uniform(-6, 6), -24 * (j + 1), 160, 22), "#fbf7ee", INK, 4, g)
        stacks.append(g)
    pop_seq(stacks, 0.2, 0.15)
    t = text("720,000", 960, 170, 180, FONT_TITLE, WHITE, INK, 14)
    t2 = text("SHEETS A YEAR", 960, 300, 90, FONT_TITLE, "#ffe066", INK, 8)
    pop(t, wt("720") if wt("720") > 0.3 else 2.6)
    pop(t2, (wt("720") if wt("720") > 0.3 else 2.6) + 0.3)
    yr = S.label_tag("1393 AD", 200, 120, size=60, fill="#fff8e8")
    pop(yr, 0.0)


def s_huge():
    S.china_palace()
    sv = Person(None, 900, 1060, 0.6, outfit="tunic", color="#5b8def", color2=WHITE, hair="queue", hair_col="#1d1d24",
                arms="up", eyes="squint", mouth="teeth")
    sh = A.paper_sheet(None, 900, 360, 380, 560, -4, A.PAPER, 0, False)
    jiggle(sv.root, 0, 3.2, 5, 3)
    jiggle(sh, 0, 3.2, 5, 3, seed=5)
    for (lab, x_, y_, rot) in (("2 FT", 900, 40, 0), ("3 FT", 1180, 360, 90)):
        t = S.label_tag(lab, x_, y_, size=56, fill="#ffe066", rot=rot)
        pop(t, 0.4 if lab == "2 FT" else 0.9)
    b = S.burst(None, 1500, 760, "HUGE!", 1.0, 8, "#ffe066", INK, 120)
    pop(b, wt("Huge") if wt("Huge") > 0.5 else 2.6)


def s_perfumed():
    S.china_palace()
    em = Person(None, 760, 1060, 0.66, arms="hip|sign", eyes="half", brows="smug", mouth="smile", **EMPEROR)
    hx, hy = hand_pos("sign", 1)
    sh = A.paper_sheet(em.root, hx, hy - 120, 160, 160, 8, "#fff3c4", 0, False)
    A.perfume_cloud(None, 1200, 380, 1.2)
    for k in range(6):
        sp = A.sparkle4(None, 1000 + (k % 3) * 120, 300 + (k // 3) * 140, 22)
        pop(sp, 0.5 + k * 0.15)
    for (lab, t) in (("SOFT", wt("soft")), ("PERFUMED", wt("perfumed"))):
        tg = S.label_tag(lab, 1520, 640 if lab == "SOFT" else 780, size=64, fill="#ffd1e8")
        pop(tg, t if t > 0.3 else 3.0)
    lab = S.label_tag("ROYAL ONLY", 760, 150, size=64, fill="#fff3c4")
    pop(lab, 0.3)


def s_fancy():
    S.china_palace()
    em = Person(None, 960, 1060, 0.72, arms="hip|chest", eyes="closed", brows="raised", mouth="smirk", **EMPEROR)
    for k in range(8):
        a = 2 * math.pi * k / 8
        sp = A.sparkle4(None, 960 + math.cos(a) * 380, 560 + math.sin(a) * 300, 30)
        pop(sp, 0.1 + k * 0.05)
    t = text("very fancy", 960, 170, 110, FONT_TITLE, "#ffe066", INK, 9, italic=True)
    pop(t, 0.0)


def s_rest_world():
    shape(rect(-300, -300, 2520, 1700), "#fff8e8")
    title_lines(["PAPER WIPING, 1300s"], 0.0, 110, 96)
    stroke(line((360, 900), (1560, 900)), INK, 10)
    for i, (lab, h, col) in enumerate((("CHINA", 560, "#c4302a"), ("REST OF WORLD", 18, "#9aa3ad"))):
        x_ = 660 + i * 600
        b = group(None, x_, 900)
        shape(rect(-140, -h, 280, h), col, INK, 9, b)
        text(lab, 0, 70, 60, FONT_TITLE, INK, parent=b)
        key(b, T(0.3), sy=0.02, ease="out")
        key(b, T(1.0), sy=1.0)
    t = S.burst(None, 1300, 560, "NOT EVEN CLOSE", 0.9, 6, "#ffe066", INK, 80)
    pop(t, wt("close") if wt("close") > 0.5 else 1.6)


def s_traveler():
    S.china_palace()
    tv = Person(None, 760, 1060, 0.68, arms="shrug", eyes="shock", brows="raised", mouth="shout", **TRAVELER)
    tv.set(0, eyes="dot", mouth="smile", arms="hip|wave")
    tws = wt("shocked") if wt("shocked") > 0.5 else 3.6
    tv.set(tws, eyes="shock", mouth="shout", arms="face" if False else "shrug")
    punch(tws, 760, 520, 1.0, 1.15)
    lab = S.label_tag("ARAB TRAVELLER, 851 AD", 960, 130, size=64, fill="#fff8e8")
    pop(lab, 0.3)
    sh = A.paper_sheet(None, 1460, 600, 260, 320, 8, A.PAPER, 0, False)
    pop(sh, tws - 0.3)


def s_wrote():
    S.china_palace()
    tv = Person(None, 560, 1060, 0.66, arms="hip|write", eyes="squint", brows="worried", mouth="flat", **TRAVELER)
    A.book(None, 760, 880, 0.6, -10, None, "#3a6bd9")
    A.quill(tv.root, *hand_pos("write", 1), 1.0, 20)
    th = group(None, 1360, 470)
    shape(rrect(-440, -260, 880, 520, 60), WHITE, INK, 9, th)
    A.lota(th, -220, 120, 0.9)
    S.check(th, -220, -140, 60)
    A.paper_sheet(th, 200, 20, 180, 220, 6, A.PAPER, 0, False)
    S.xmark(th, 200, 20, 80)
    text("water", -220, 200, 50, FONT_HAND, INK, parent=th)
    text("just paper?!", 200, 200, 50, FONT_HAND, INK, parent=th)
    pop(th, 0.4)


def s_remember():
    S.china_palace()
    tv = Person(None, 960, 1060, 0.72, arms="hip|wave", eyes="dot", mouth="smile", **TRAVELER)
    dim(0.25)
    ring = shape(circle(960, 560, 380), None, "#e8302a", 16)
    pop(ring, 0.1)
    note_ = group(None, 1420, 300, rot=8)
    shape(rect(-160, -110, 320, 220), "#ffe066", INK, 8, note_)
    text("REMEMBER", 0, -30, 54, FONT_TITLE, INK, parent=note_)
    text("ME!", 0, 40, 64, FONT_TITLE, "#c43a3a", parent=note_)
    pop(note_, 0.5)
    meter([("COMFORT", 8), ("EMPEROR", "11/10")], 1.2, 450, 560, 0.75)
    cam(T(0), 960, 540, 1.0, ease="lin")
    cam(T(2.8), 960, 540, 1.06)


# ------------------------------------------------------------------ LEVEL 5 Medieval
def s_l5_card():
    S.castle_scene()
    A.castle(None, 960, 860, 0.7)
    card = S.level_card(5, "MEDIEVAL EUROPE")
    pop(card, 0.1)


def s_garderobe():
    S.castle_scene()
    c = A.castle(None, 640, 1180, 1.25)
    t = S.label_tag("GARDEROBE", 1180, 260, size=70, fill="#fff8e8")
    stroke(line((1080, 300), (1000, 380)), INK, 8)
    pop(t, 0.1)
    photo("garderobe", 1500, 640, 600, caption="a real one", t=0.7)


def s_chute():
    shape(rect(-300, -300, 2520, 1700), Grad([(0, "#9fd4f7"), (1, "#eaf7ff")], (0, 0), (0, 700)))
    shape(rect(200, 0, 700, 900), "#c9c3b4", INK, 10)
    for row in range(14):
        for col in range(6):
            shape(rect(210 + col * 115 + (55 if row % 2 else 0), 10 + row * 64, 105, 56), "#bdb6a6", None, 0)
    shape(rect(200, 0, 700, 900), None, INK, 10)
    shape(rect(900, 300, 220, 130), "#a8a192", INK, 9)
    shape(rect(940, 280, 140, 30), "#8a5a32", INK, 7)
    shape(rect(985, 290, 50, 20), "#2a2520", None, 0)
    shape(rect(985, 430, 50, 420), "#3a332c", INK, 6)
    shape(rect(-300, 860, 2520, 300), "#5a8a7a", INK, 10)
    for k in range(10):
        stroke(smooth([(k * 220 - 100, 920), (k * 220 - 60, 905), (k * 220 - 20, 920)], closed=False), "#86b4a4", 7)
    st = you(1010, 280 + 100 * 0.8, 0.8, legs="sit", arms="hips", eyes="dot", mouth="flat")
    dg = group(None, 1010, 330)
    shape(blob(0, 0, 16, seed=3, n=6), "#7a4a22", INK, 4, dg)
    tm = wt("moat") if wt("moat") > 1.0 else 4.6
    key(dg, T(tm - 1.6), 1010, 330, ease="in")
    key(dg, T(tm), 1010, 880)
    sp = A.splash(None, 1010, 880, 0.7, "#86b4a4")
    pop(sp, tm, d=0.15)
    for (lab, x_, y_, w) in (("STONE SEAT", 1480, 260, "stone"), ("STRAIGHT DOWN", 1480, 560, "straight"), ("THE MOAT", 1480, 800, "moat")):
        t = S.label_tag(lab, x_, y_, size=58, fill="#fff8e8")
        pop(t, wt(w) if wt(w) > 0.0 else 0.5)


def s_moat():
    shape(rect(-300, -300, 2520, 1700), Grad([(0, "#9fd4f7"), (1, "#eaf7ff")], (0, 0), (0, 600)))
    A.castle(None, 960, 700, 0.9, garderobe=True, moat=False)
    shape(rect(-300, 700, 2520, 600), "#5a8a7a", INK, 10)
    kn = Person(None, 960, 1200, 0.6, arms="fist", eyes="angry", brows="angry", mouth="teeth", **dict(outfit="armor", color="#c43a3a",
                                                                                                         color2=WHITE, hat="helmet"))
    shape(rect(-300, 830, 2520, 600), "#5a8a7a", None, 0, alpha=0.9)
    for k in range(10):
        stroke(smooth([(k * 220 - 100, 860), (k * 220 - 60, 845), (k * 220 - 20, 860)], closed=False), "#86b4a4", 7)
    bob(kn.root, T(0), T(3.7), 10, 0.8)
    lab = S.label_tag("ATTACK PLAN", 400, 160, size=60, fill="#fff8e8", rot=-6)
    pop(lab, 0.5)


def s_dont():
    shape(rect(-300, -300, 2520, 1700), "#5a8a7a")
    kn = Person(None, 960, 1700, 1.3, arms="none", eyes="shock", brows="raised", mouth="shout",
                **dict(outfit="armor", color="#c43a3a", color2=WHITE, hat="helmet"))
    sh = shape(circle(960, 300, 60), "#000000", None, 0, alpha=0.35)
    key(sh, T(0), s=0.3, ease="in")
    key(sh, T(1.6), s=6.0)
    t = text("maybe don't.", 960, 980, 110, FONT_TITLE, WHITE, INK, 9)
    pop(t, 0.6)


def s_wipe_menu():
    S.stone_room()
    items = [("Hay", "1 penny", lambda g: A.hay(g, -330, 50, 0.3)),
             ("Straw", "1 penny", lambda g: [stroke(line((-360 + k * 10, 30), (-300 + k * 6, -40)), "#e8c45a", 8, g) for k in range(6)]),
             ("Moss", "free", lambda g: A.moss(g, -320, 0, 0.4)),
             ("Rags", "2 pennies", lambda g: A.rag(g, -320, 0, 0.4)),
             ("Old wool", "3 pennies", lambda g: A.wool(g, -320, 0, 0.45))]
    board, rows = S.menu_board(items, None, 860, 540, 0.82, "MEDIEVAL MENU")
    for r, w in zip(rows, ("hay", "straw", "moss", "rags", "wool")):
        pop(r, wt(w), k=0.3)
    gr = grug(1620, 1060, 0.55, arms="hip|present", flip=True, eyes="dot", mouth="grin")
    talk(gr, 0, 4.6)


def s_viking_moss():
    S.stone_room(torch=False)
    a1 = Person(None, 520, 1060, 0.64, arms="hold|rest", eyes="wide", brows="raised", mouth="o", **ARCH)
    A.tweezers(a1.root, *hand_pos("hold", -1), 1.1, 30)
    m = A.moss(None, 1140, 520, 1.6, seeds=True)
    mg = A.magnifier(None, 1240, 620, 1.4, -20)
    pop(m, 0.2)
    lab = S.label_tag("VIKING-AGE MOSS, SCOTLAND", 960, 130, size=60, fill="#fff8e8")
    pop(lab, 0.0)
    for (lab_, x_, y_, w) in (("seeds", 1580, 420, "seeds"), ("nut shells", 1580, 560, "nut")):
        t = S.label_tag(lab_, x_, y_, size=50, fill="#e4f5d6")
        pop(t, wt(w) if wt(w) > 0.3 else 3.0)


def s_how_you_think():
    S.stone_room(torch=False)
    a1 = Person(None, 560, 1060, 0.64, arms="hold|nose", eyes="squint", brows="worried", mouth="wobble", **ARCH)
    m = A.moss(a1.root, *hand_pos("hold", -1), 0.6, seeds=True)
    gr = grug(1460, 1060, 0.6, arms="hip|thumbs", eyes="half", brows="smug", mouth="smirk")
    talk(gr, 0, 3.2, open_="open", closed="smirk")
    t = text("...", 560, 260, 160, FONT_TITLE, INK)
    pop(t, 1.0)
    A.stink(a1.root, -100, -820, 1.4)


def s_kings():
    S.tudor_room()
    A.close_stool(None, 960, 1000, 1.2)
    hk = Person(None, 960, 1000 - 330 * 1.2 + 220 * 0.62, 0.62, legs="sit", arms="hip", eyes="half", brows="smug", mouth="smile",
                **HENRY)
    t = text("KINGS HAD IT EASIER", 960, 130, 100, FONT_TITLE, "#ffe066", INK, 9)
    pop(t, 0.0)


def s_groom():
    S.tudor_room()
    photo("henry8", 330, 470, 400, caption="Henry VIII", t=0.0)
    A.close_stool(None, 1000, 1000, 1.0)
    hk = Person(None, 1000, 1000 - 330 + 220 * 0.55, 0.55, legs="sit", arms="hip", eyes="dot", mouth="smile", **HENRY)
    gm = Person(None, 1500, 1060, 0.6, arms="hold|sign", eyes="dot", brows="raised", mouth="smile", **GROOM)
    A.towel(gm.root, *hand_pos("sign", 1), 1.0, 0)
    A.basin(gm.root, *hand_pos("hold", -1), 0.9)
    t = title_lines(["THE GROOM", "OF THE STOOL"], wt("groom") if wt("groom") > 0.5 else 1.6, 110, 100)


def s_argue():
    S.study()
    for i, (x_, txt, col) in enumerate(((560, "DID WIPE", "#ffd0c8"), (1360, "DIDN'T WIPE", "#d6f0ff"))):
        shape(rect(x_ - 150, 760, 300, 300), "#6b4a2f", INK, 9)
        p = Person(None, x_, 1060, 0.55, outfit="tweed", color=("#8a6a3a", "#6a7a8a")[i], color2=WHITE, hair=("bald", "short")[i],
                   hair_col=("#bbbbbb", "#3a2a1f")[i], beard=("full", "none")[i], beard_col="#bbbbbb", arms=("hip|point", "point|hip")[i],
                   flip=(i == 1), eyes="angry", brows="angry", mouth="shout")
        talk(p, 0, 3.2, open_="shout", closed="teeth")
        sg = S.label_tag(txt, x_, 220, size=64, fill=col, rot=(-5, 5)[i])
        pop(sg, 0.2 + i * 0.5)
    gm = Person(None, 960, 1060, 0.42, arms="shrug", eyes="side", brows="worried", mouth="wobble", **GROOM)
    A.sweat(gm.root, 160, -820, 2.0)
    q = A.qmark(None, 960, 520, 0.9, "#ffe066")
    pop(q, 1.0)


def s_powerful():
    S.tudor_room()
    A.holy_glow(None, 960, 560, 380, "#fff3a6", 16, 0.6)
    gm = Person(None, 960, 1060, 0.7, arms="hip|sign", eyes="half", brows="smug", mouth="smirk", **GROOM)
    A.towel(gm.root, *hand_pos("sign", 1), 1.0, 0)
    for i, x_ in enumerate((360, 1560)):
        nb = Person(None, x_, 1060, 0.5, outfit="doublet", color=("#2f7a4a", "#7a3fd2")[i], color2="#f2c230", hat="tudor",
                    hair="short", arms="pray", eyes="closed", mouth="smile", flip=(i == 1))
        key(nb.root, T(0.2), rot=0, ease="out")
        key(nb.root, T(0.6), rot=(14, -14)[i])
    t = text("MOST POWERFUL JOB", 960, 130, 100, FONT_TITLE, "#ffe066", INK, 9)
    pop(t, wt("powerful") if wt("powerful") > 0.3 else 1.0)


def s_resume():
    S.tudor_room()
    r = A.resume(None, 760, 560, 1.4, -4)
    pop(r, 0.0)
    gm = Person(None, 1480, 1060, 0.6, arms="hip|thumbs", eyes="happy", mouth="grin", **GROOM)
    t = S.burst(None, 1480, 240, "HIRED!", 0.9, 8, "#6cc04a", WHITE, 100)
    pop(t, 1.0)


def s_rabelais():
    S.study()
    photo("rabelais", 330, 470, 400, caption="François Rabelais", t=0.0)
    shape(rect(760, 760, 900, 60), "#6b4a2f", INK, 9)
    rb = Person(None, 1100, 1060, 0.62, outfit="robe", color="#2c2c34", color2="#7a2a2a", hat="beret", hat_col="#2c2c34", hair="short",
                hair_col="#3a2a1f", beard="goatee", arms="hip|write", eyes="squint", mouth="smirk")
    A.quill(rb.root, *hand_pos("write", 1), 1.0, 20)
    bk = A.book(None, 1500, 600, 0.9, 8, "GARGANTUA\n1534", "#7a2a2a")
    pop(bk, wt("joke") if wt("joke") > 0.5 else 2.6)
    lab = S.label_tag("a joke chapter", 1500, 900, size=52, fill="#fff8e8")
    pop(lab, wt("joke") if wt("joke") > 0.5 else 2.6)


def s_giant():
    S.meadow()
    gk = Person(None, 760, 1180, 1.05, outfit="tunic", color="#5b8def", color2=WHITE, hair="curly", hair_col="#c4702a", chubby=True,
                arms="hip|sign", eyes="dot", brows="raised", mouth="grin")
    A.clipboard(gk.root, *hand_pos("sign", 1), 0.8, 6, lines=("hat", "pillow", "cat", "goose"), title="WIPERS")
    t = S.label_tag("TEST #1 of 40", 1500, 200, size=70, fill="#fff8e8")
    pop(t, wt("tests") if wt("tests") > 0.3 else 1.0)
    for (fn, x_, y_) in ((A.fancy_hat, 1300, 900), (A.pillow, 1600, 960), (lambda p, x, y, s: A.book(p, x, y, s, 20, None), 1800, 880)):
        o = fn(None, x_, y_, 0.7)
        pop(o, 1.2)


def s_hat_pillow():
    S.meadow()
    ts = [wt("hat"), wt("pillow"), wt("cat")]
    panels = []
    for i, (lab, fn) in enumerate((("HAT", lambda g: A.fancy_hat(g, 0, 40, 1.0)),
                                   ("PILLOW", lambda g: A.pillow(g, 0, 0, 1.1)),
                                   ("CAT", lambda g: A.cat(g, -40, 140, 0.8, "hiss")))):
        g = group(None, 360 + i * 600, 520)
        shape(rrect(-260, -260, 520, 520, 40), "#fff8e8", INK, 10, g)
        with clipping(("rect", 360 + i * 600 - 255, 265, 360 + i * 600 + 255, 775)):
            fn(g)
        text(lab, 0, 330, 80, FONT_TITLE, WHITE, INK, 7, g)
        pop(g, ts[i])
    S.check(None, 520, 330, 50)
    S.check(None, 1120, 330, 50)
    q = S.xmark(None, 1720, 330, 50)
    pop(q, ts[2] + 0.4)


def s_not_well():
    S.meadow()
    gk = Person(None, 760, 1180, 1.05, outfit="tunic", color="#5b8def", color2=WHITE, hair="curly", hair_col="#c4702a", chubby=True,
                arms="face" if False else "up", eyes="cry", brows="worried", mouth="shout")
    ct = A.cat(None, 1300, 900, 0.9, "hiss", flip=True)
    jiggle(ct, 0, 2.0, 10, 2)
    for k in range(4):
        sc = stroke(line((300 + k * 60, 300), (500 + k * 60, 700)), "#e8302a", 14)
        pop(sc, 0.2 + k * 0.1, d=0.08)
    shake(T(0.2), T(1.2), 16)
    b = S.burst(None, 1500, 220, "REEOWR!", 1.0, 8, "#ff7a1e", WHITE, 100)
    pop(b, 0.2)


def s_winner():
    S.stage()
    t = text("AND THE WINNER IS...", 960, 300, 110, FONT_TITLE, "#ffe066", INK, 9)
    pop(t, 0.0)
    for k in range(5):
        d = A.sparkle4(None, 600 + k * 180, 700, 30)
        pop(d, 0.1 * k)


def s_goose():
    S.stage()
    A.podium(None, 960, 1000, 1.3, 1, 340)
    A.holy_glow(None, 960, 440, 300, "#fff3a6", 16, 0.55)
    gs = A.goose(None, 920, 1000 - 260 * 1.3, 1.1, "angry")
    pop(gs, 0.0)
    t = text("THE GOOSE", 960, 150, 140, FONT_TITLE, WHITE, INK, 12)
    pop(t, wt("goose") if wt("goose") > 0.5 else 1.8)
    tr = A.trophy(None, 1460, 900, 0.8, "#1 WIPER")
    pop(tr, 0.6)
    for k in range(8):
        cf = shape(rect(200 + k * 210, 100, 22, 34), ("#ff5a4a", "#3a6bd9", "#ffd23a", "#6cc04a")[k % 4], None, 0)
        key(cf, T(0), 200 + k * 210, -50, rot=0, ease="lin")
        key(cf, T(3.0), 240 + k * 210, 900, rot=500)


def s_dont_try():
    S.study()
    gs = A.goose(None, 660, 1040, 1.1, "angry", briefcase=True)
    lw = A.paper_sheet(None, 1060, 560, 300, 380, 8, A.PAPER, 5, True, None)
    text("LAWSUIT", 1060, 430, 52, FONT_TITLE, "#c43a3a", rot=8)
    pop(lw, 0.6)
    wn = group(None, 960, 130)
    shape(rrect(-560, -70, 1120, 140, 30), "#ffd23a", INK, 10, wn)
    text("DO NOT TRY THIS AT HOME", 0, 0, 72, FONT_TITLE, INK, parent=wn)
    pop(wn, 0.0)
    meter([("COMFORT", 5), ("GOOSE", 0)], wt("goose") if wt("goose") > 0.5 else 1.8, 1500, 640, 0.78)
