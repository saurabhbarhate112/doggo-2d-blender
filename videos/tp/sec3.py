"""LEVEL 6 Farm America + LEVEL 7 toilet paper + twist + ending   6:00 - 8:25"""
from .common import *
from .sec1 import bubble, note
from .sec2 import TRAVELER

FARMER = dict(outfit="overalls", color="#e8e2d0", hat="straw", hair="short", hair_col="#6b4a2f", beard="stubble")
GENT = dict(outfit="suit", color="#2c2c34", color2=WHITE, hat="tophat", hair="short", hair_col="#3a2a1f", beard="moustache",
            beard_col="#3a2a1f")
LADY = dict(outfit="dress", color="#ff8fb0", color2=WHITE, hair="bun", hair_col="#c4702a", hat="none")


def aloe(parent, x, y, s=1.0):
    g = group(parent, x, y, s=s)
    shape(rrect(-90, -60, 180, 120, 20), "#e98c5a", INK, 8, g)
    for k in range(7):
        a = math.radians(-160 + k * 23)
        shape(smooth([(0, -50), (math.cos(a) * 60 - 20, -50 + math.sin(a) * 60), (math.cos(a) * 200, -60 + math.sin(a) * 200, "k"),
                      (math.cos(a) * 60 + 20, -50 + math.sin(a) * 60)]), "#6cbf6a", INK, 6, g)
    return g


def flag(parent, x, y, cols, s=1.0, horizontal=False, wheel=False):
    g = group(parent, x, y, s=s)
    tube([(0, 240), (0, -60)], "#9aa3ad", 12, g, lw=5)
    n = len(cols)
    for i, c in enumerate(cols):
        if horizontal:
            shape(rect(0, -60 + i * 120 / n, 180, 120 / n), c, None, 0, g)
        else:
            shape(rect(i * 180 / n, -60, 180 / n, 120), c, None, 0, g)
    if wheel:
        shape(circle(90, 0, 16), None, "#1f3a8a", 4, g)
    shape(rect(0, -60, 180, 120), None, INK, 6, g)
    return g


def sub_button(parent, x, y, s=1.0):
    g = group(parent, x, y, s=s)
    shape(rrect(-260, -70, 520, 140, 30), "#e8302a", INK, 10, g)
    text("SUBSCRIBE", 0, 0, 80, FONT_TITLE, WHITE, parent=g)
    bg = group(g, 330, 0)
    shape(smooth([(-40, 30), (-40, -10), (-26, -40), (0, -50), (26, -40), (40, -10), (40, 30)]), "#ffd23a", INK, 7, bg)
    shape(circle(0, 42, 10), "#ffd23a", INK, 5, bg)
    return g


def crowd(y=1060, s=0.45, xs=(220, 520, 820, 1120, 1420, 1720)):
    from .sec1 import TOGA, GREEK
    from .sec2 import EMPEROR, HENRY
    specs = [TOGA, GREEK, EMPEROR, HENRY, FARMER, GENT]
    out = []
    for x_, sp in zip(xs, specs):
        out.append(Person(None, x_, y, s, arms="wave|rest", eyes="happy", mouth="grin", **sp))
    return out


# ------------------------------------------------------------------ LEVEL 6 Farm
def s_l6_card():
    S.farm()
    oh = A.outhouse(None, 700, 960, 1.0)
    for k in range(5):
        f = A.fly(None, 900 + k * 70, 420 + math.sin(k) * 30, 1.2)
        key(f, T(0), 700 + k * 70, 420 + (k % 2) * 30, ease="lin")
        key(f, T(3.7), 1000 + k * 70, 380 + ((k + 1) % 2) * 30)
    card = S.level_card(6, "FARM AMERICA")
    pop(card, 0.1)
    gr = grug(1500, 1060, 0.55, arms="hip|present", flip=True, eyes="dot", mouth="grin")
    talk(gr, 0, 3.7)


def s_corn():
    S.farm()
    A.outhouse(None, 560, 980, 1.0, door_open=True)
    tc = wt("corn") if wt("corn") > 0.3 else 1.2
    A.holy_glow(None, 1180, 520, 300, "#fff3a6", 14, 0.5)
    cc = A.corn_cob(None, 1180, 520, 1.4, -12)
    pop(cc, tc)
    lab = text("DRIED CORN COBS", 1180, 130, 100, FONT_TITLE, WHITE, INK, 9)
    pop(lab, tc + 0.2)
    st = you(1650, 1000, 1.15, eyes="dot", mouth="flat", arms="down")
    st.set(tc + 0.4, eyes="wide", mouth="scream", arms="face")
    q = A.qmark(None, 560, 300, 1.0, "#ffe066")
    show(q, None, T(tc))


def s_joke():
    S.farm()
    fm = Person(None, 420, 1060, 0.66, arms="hip|present", eyes="laugh", mouth="laugh", **FARMER)
    talk(fm, 0, 7.4, open_="laugh", closed="grin")
    bk = group(None, 1100, 900)
    shape(path("M-260,0 L260,0 L220,160 L-220,160 Z"), "#b07a45", INK, 10, bk)
    for k in range(5):
        stroke(line((-240 + k * 120, 10), (-210 + k * 105, 150)), "#8a5a32", 6, bk)
    for i, (col, w) in enumerate((("red", "red"), ("white", "white"), ("red", "another"))):
        cg = group(None, 860 + i * 240, 560)
        A.corn_cob(cg, 0, 0, 0.9, 8, col)
        text(str(i + 1) if i < 2 else "?", 0, -270, 90, FONT_TITLE, WHITE, INK, 8, cg)
        pop(cg, wt(w, 1.0) if wt(w, 1.0) > 0.5 else 2.0 + i * 1.5)
    gr = grug(1700, 1060, 0.5, arms="clap", eyes="laugh", mouth="laugh", flip=True)
    show(gr.root, T(5.5))


def s_paper_arrived():
    S.farm()
    shape(poly([(860, -100), (1060, -100), (1260, 900), (660, 900)]), "#fff6c4", None, 0, alpha=0.5)
    for k in range(5):
        sh = A.paper_sheet(None, 960, 0, 160, 200, 0, A.PAPER, 3, False)
        key(sh, T(0), 760 + k * 100, -150 - k * 80, rot=-20 + k * 10, ease="lin")
        key(sh, T(3.0), 760 + k * 100 + (k % 2) * 60, 520 + (k % 3) * 80, rot=20 - k * 8)
    for k in range(4):
        n = note(None, 700 + k * 170, 300 + (k % 2) * 70, 1.0, "#fff3a6")
        pop(n, 0.4 + k * 0.25)
    st = you(400, 1000, 1.2, eyes="wide", mouth="smile", arms="up")


def s_almanac():
    S.planks()
    al = A.almanac(None, 960, 560, 1.6, -3)
    ring = shape(circle(960 - 110 * 1.6, 560 - 170 * 1.6, 60), None, "#e8302a", 12)
    pop(ring, wt("hole") if wt("hole") > 0.3 else 1.6)
    lab = S.label_tag("THE HOLE", 420, 160, size=70, fill="#ffe066")
    pop(lab, wt("hole") if wt("hole") > 0.3 else 1.6)
    nl = S.label_tag("+ a nail", 1500, 220, size=60, fill="#fff8e8")
    pop(nl, wt("nail") if wt("nail") > 0.3 else 3.4)


def s_nails():
    S.planks(None, "#9a6a3a")
    shape(rect(560, 760, 800, 320), "#8a5a32", INK, 10)
    shape(ellipse(960, 770, 120, 40), "#2a1d14", INK, 8)
    A.almanac(None, 1500, 430, 0.8, -3)
    shape(path("M760,180 A60,60 0 1 1 760,300 A46,46 0 1 0 760,180 Z"), "#fff3a6", None, 0, alpha=0.8)
    gr = grug(380, 1060, 0.55, arms="hip|point", eyes="half", brows="smug", mouth="smirk")
    talk(gr, 0, 2.8, open_="open", closed="smirk")
    t = S.label_tag("the outhouse", 960, 120, size=64, fill="#fff8e8")
    pop(t, wt("outhouse") if wt("outhouse") > 0.3 else 1.6)


def s_sears():
    S.farm(barn=False)
    np_ = A.newspaper(None, 480, 600, 1.0, -8)
    pop(np_, wt("newspapers") if wt("newspapers") > 0.3 else 0.8)
    cat_ = A.catalog(None, 1150, 600, 1.4, 4)
    pop(cat_, wt("Sears") if wt("Sears") > 0.3 else 2.6)
    lab = S.label_tag("GIANT!", 1500, 260, size=70, fill="#ffe066", rot=8)
    pop(lab, wt("giant") if wt("giant") > 0.3 else 2.4)
    st = you(1700, 1000, 1.0, eyes="wide", mouth="o", arms="up")


def s_glossy():
    S.farm(barn=False)
    c = A.catalog(None, 760, 560, 1.15, -4, glossy=True, open_=True)
    lab = S.label_tag("LEGEND SAYS...", 760, 110, size=64, fill="#fff8e8")
    pop(lab, 0.0)
    for i, x_ in enumerate((1450, 1720)):
        fm = Person(None, x_, 1060, 0.5, arms="hip|sign", eyes="angry", brows="angry", mouth="shout", flip=True, **FARMER)
        hx, hy = hand_pos("sign", 1)
        A.paper_sheet(fm.root, hx, hy - 150, 220, 260, 6, A.PAPER, 4, False)
        pop(fm.root, wt("complained") if wt("complained") > 0.3 else 3.2)


def s_spreads():
    shape(rect(-300, -300, 2520, 1700), "#fff8e8")
    for i, (lab, ok) in enumerate((("NORMAL PAPER", True), ("GLOSSY PAPER", False))):
        g = group(None, 560 + i * 800, 500)
        shape(rrect(-320, -300, 640, 600, 40), WHITE, INK, 10, g)
        A.paper_sheet(g, 0, -20, 300, 360, -6, A.PAPER if ok else "#ffffff", 0, False)
        if not ok:
            for k in range(3):
                shape(poly([(-120 + k * 90, -200), (-80 + k * 90, -200), (-140 + k * 90, 160), (-180 + k * 90, 160)]), "#dff4ff", None, 0, g,
                      alpha=0.8)
            stroke(smooth([(-90, 60), (0, 40), (90, 70)], closed=False), "#8a5a32", 26, g, alpha=0.8)
            S.xmark(g, 220, -220, 60)
            text("SPREADS", 0, 230, 70, FONT_TITLE, "#c43a3a", parent=g)
        else:
            S.check(g, 220, -220, 60)
            text("WIPES", 0, 230, 70, FONT_TITLE, "#2f8a3a", parent=g)
        pop(g, 0.2 + i * (wt("spreads") - 0.2 if wt("spreads") > 0.5 else 1.6))
    meter([("COMFORT", 3), ("CORN", "why")], 3.6, 960, 560, 0.85)


# ------------------------------------------------------------------ LEVEL 7 toilet paper is born
def s_l7_card():
    S.sepia()
    card = S.level_card(7, "TOILET PAPER IS BORN")
    pop(card, 0.0)
    gt = Person(None, 640, 1040, 0.62, arms="hip|present", eyes="dot", mouth="grin", **GENT)
    bx = A.gayetty_box(None, 1260, 640, 1.1, -4)
    pop(bx, wt("toilet", 3.0) if wt("toilet", 3.0) > 1.0 else 5.0)
    lab = S.label_tag("JOSEPH GAYETTY, NEW YORK, 1857", 960, 960, size=56, fill="#f6e2c0")
    pop(lab, wt("Gayetty") if wt("Gayetty") > 0.5 else 3.0)


def s_aloe():
    S.sepia()
    for k in range(6):
        A.paper_sheet(None, 700 + k * 6, 560 - k * 10, 360, 420, -4 + k, "#f6ecd6", 0, False)
    al = aloe(None, 1320, 760, 1.4)
    pop(al, wt("aloe") if wt("aloe") > 0.3 else 1.2)
    st = A.stamp(None, 720, 820, "MEDICINE", 0.9, -8, "#2f6e4a", 80)
    pop(st, wt("medicine") if wt("medicine") > 0.3 else 2.2, d=0.12, k=1.6, ease="out")


def s_signed():
    S.sepia()
    sh = A.paper_sheet(None, 700, 560, 460, 560, -4, "#f6ecd6", 0, False)
    t = text("J.C. GAYETTY", 700, 520, 60, FONT_TITLE, "#d9c9a0", rot=-4)
    t2 = text("N.Y.", 700, 600, 60, FONT_TITLE, "#d9c9a0", rot=-4)
    ring = shape(ellipse(700, 560, 230, 120, rot=-4), None, "#e8302a", 10)
    pop(ring, 0.6)
    gt = Person(None, 1400, 1040, 0.62, arms="hip|write", eyes="closed", brows="raised", mouth="grin", **GENT)
    A.quill(gt.root, *hand_pos("write", 1), 1.0, 20)
    for k in range(4):
        sp = A.sparkle4(None, 1250 + k * 90, 330 + (k % 2) * 60, 24)
        pop(sp, 1.8 + k * 0.1)


def s_scott():
    S.sepia()
    for i, x_ in enumerate((620, 1300)):
        b = Person(None, x_, 1040, 0.6, arms="hip|sign", eyes="dot", mouth="grin", flip=(i == 1), **GENT)
        A.tp_roll(b.root, hand_pos("sign", 1)[0], hand_pos("sign", 1)[1] + 60, 0.9)
    lab = S.label_tag("THE SCOTT BROTHERS, 1890", 960, 140, size=64, fill="#f6e2c0")
    pop(lab, 0.2)


def s_fair():
    S.sepia()
    r = A.tp_roll(None, 960, 760, 1.6, "full", label="???")
    pop(r, 0.0)
    for i, x_ in enumerate((480, 1440)):
        b = Person(None, x_, 1040, 0.6, arms="facepalm|rest" if i == 0 else "rest|facepalm", eyes="side", mouth="wobble", flip=(i == 1),
                   **GENT)
    gr = grug(1700, 1060, 0.4, arms="hip|thumbs", eyes="closed", mouth="smile")
    show(gr.root, T(wt("Fair") if wt("Fair") > 1.0 else 3.0))
    t = text("Fair.", 960, 300, 120, FONT_TITLE, WHITE, INK, 9)
    pop(t, wt("Fair") if wt("Fair") > 1.0 else 3.0)


def s_perforated():
    shape(rect(-300, -300, 2520, 1700), "#fff8e8")
    r = A.tp_roll(None, 760, 900, 2.0, "perforated")
    sq = A.paper_sheet(None, 1360, 520, 300, 300, 10, WHITE, 0, False)
    move(sq, 0.4, 1.4, 1360, 520)
    key(sq, T(0.2), 760, 560, rot=0, ease="out")
    key(sq, T(1.2), 1360, 520, rot=10)
    t = S.burst(None, 1400, 220, "PERFORATED!", 0.9, 8, "#ffe066", INK, 90)
    pop(t, wt("perforated") if wt("perforated") > 0.3 else 0.6)


def s_patent():
    S.sepia()
    p = photo("wheeler_patent", 760, 540, 520, caption="US patent, 1891", t=0.0)
    ring = shape(ellipse(700, 290, 160, 90, rot=-10), None, "#e8302a", 12)
    pop(ring, wt("over") if wt("over") > 0.5 else 3.0)
    t = S.label_tag("OVER!", 1350, 360, size=110, fill="#ffe066", rot=6)
    pop(t, wt("over") if wt("over") > 0.5 else 3.0)
    t2 = S.label_tag("not under", 1350, 560, size=70, fill="#fff8e8", rot=-4)
    pop(t2, wt("under") if wt("under") > 0.5 else 4.0)


def s_argument():
    S.bathroom()
    for i, (x_, txt) in enumerate(((440, "OVER"), (1480, "UNDER"))):
        st = you(x_, 1000, 1.15, eyes="angry", mouth="scream", arms="up", flip=(i == 1))
        sg = A.sign(None, x_ + (120 if i == 0 else -120), 700, txt, 0.8, (-6, 6)[i], col=("#d6f0ff", "#ffd0c8")[i], size=70)
        jiggle(st.root, 0, 3.2, 4, 3, seed=i)
    gr = grug(960, 1060, 0.55, arms="hip|sign", eyes="half", brows="angry", mouth="flat")
    A.gavel(gr.root, *hand_pos("sign", 1), 1.2, -20)
    talk(gr, 0, 3.2, open_="open", closed="flat")


def s_over():
    S.bathroom()
    gr = grug_bust(1300, 1.0, arms="hip|sign", eyes="closed", brows="angry", mouth="shout")
    A.gavel(gr.root, *hand_pos("sign", 1), 1.3, -60)
    st = A.stamp(None, 600, 520, "OVER", 1.5, -10, "#e8302a", 140)
    pop(st, 0.05, d=0.1, k=1.8, ease="out")
    shake(T(0.05), T(0.5), 18)


def s_hurts():
    S.bathroom(dark=True)
    vignette(0.7)
    gr = grug_bust(960, 1.3, arms="hip", eyes="wide", brows="worried", mouth="wobble")
    cam(T(0), 960, 520, 1.0, ease="in")
    cam(T(2.2), 960, 440, 1.25)
    talk(gr, 0, 2.2, open_="open", closed="wobble")


def s_splinter_ad():
    S.sepia()
    lady = Person(None, 600, 1040, 0.66, arms="hip|present", eyes="happy", mouth="grin", **LADY)
    r = A.tp_roll(None, 920, 640, 0.9)
    t1 = text("NOW", 1380, 280, 110, FONT_TITLE, "#7a2a2a")
    t2 = text("SPLINTER", 1380, 420, 140, FONT_TITLE, "#7a2a2a", "#f6e2c0", 0)
    t3 = text("-FREE!", 1380, 560, 140, FONT_TITLE, "#c43a3a")
    tsp = wt("Splinter") if wt("Splinter") > 0.5 else 3.6
    for k, t in enumerate((t1, t2, t3)):
        pop(t, tsp - 0.4 + k * 0.2)
    yr = S.label_tag("ADVERT, 1935", 1380, 800, size=60, fill="#f6e2c0")
    pop(yr, 0.3)


def s_splinter_free():
    S.bathroom(dark=True)
    gr = grug_bust(960, 1.25, arms="facepalm|hip", eyes="shock", brows="raised", mouth="o")
    talk(gr, 0, 4.6, open_="o", closed="wobble")
    t1 = text("SPLINTER...", 960, 140, 120, FONT_TITLE, WHITE, INK, 10)
    t2 = text("FREE?!", 960, 270, 120, FONT_TITLE, "#ffe066", INK, 10)
    pop(t1, 0.0)
    pop(t2, wt("free", 1.0) if wt("free", 1.0) > 1.0 else 2.8)
    cam(T(0), 960, 540, 1.0, ease="lin")
    cam(T(4.6), 960, 500, 1.12)


def s_wasnt():
    S.bathroom()
    r = A.tp_roll(None, 960, 1000, 2.2, "hedgehog")
    st = you(960, 1000 - 210 * 2.2 + 100 * 1.2, 1.2, legs="sit", arms="up", eyes="spiral", mouth="scream")
    jiggle(st.root, 0.2, 2.0, 8, 2)
    b = S.burst(None, 1500, 240, "OUCH!", 1.0, 8, "#ff5a4a", WHITE, 120)
    pop(b, 0.3)
    meter([("COMFORT", 7), ("SPLINTERS", "sometimes")], 1.8, 450, 560, 0.75)


# ------------------------------------------------------------------ twist
def s_winner_q():
    S.stage()
    A.podium(None, 960, 1000, 1.3, 1, 340)
    r = A.tp_roll(None, 960, 1000 - 260 * 1.3, 1.3)
    pop(r, 0.0)
    q = A.qmark(None, 1240, 400, 1.4, "#ffe066", 12)
    pop(q, 0.8)
    t = text("THE WINNER?", 960, 160, 120, FONT_TITLE, WHITE, INK, 10)
    pop(t, 0.2)


def s_twist():
    S.vortex()
    t = S.burst(None, 960, 540, "TWIST!", 1.4, -8, "#ffe066", INK, 160)
    pop(t, 0.0, d=0.2, k=0.3)
    key(t, T(0.2), rot=-8, ease="lin")
    key(t, T(1.6), rot=8)


def s_callback():
    S.china_palace()
    tv = Person(None, 960, 1060, 0.72, arms="hip|wave", eyes="half", brows="smug", mouth="smirk", **TRAVELER)
    note_ = group(None, 1420, 300, rot=8)
    shape(rect(-160, -110, 320, 220), "#ffe066", INK, 8, note_)
    text("REMEMBER", 0, -30, 54, FONT_TITLE, INK, parent=note_)
    text("ME?", 0, 40, 64, FONT_TITLE, "#c43a3a", parent=note_)
    pop(note_, 0.2)
    yr = S.label_tag("851 AD", 520, 200, size=70, fill="#fff8e8")
    pop(yr, wt("851") if wt("851") > 0.3 else 1.4)
    th = group(None, 520, 600)
    shape(rrect(-260, -170, 520, 340, 50), WHITE, INK, 9, th)
    A.paper_sheet(th, -90, 0, 120, 150, 6, A.PAPER, 0, False)
    text("vs", 10, 0, 60, FONT_TITLE, INK, parent=th)
    A.lota(th, 130, 70, 0.6)
    pop(th, wt("paper") if wt("paper") > 0.5 else 3.4)


def s_agrees():
    S.space()
    gl = A.globe(None, 760, 560, 380)
    key(gl, T(0), rot=0, ease="lin")
    key(gl, T(3.1), rot=-40)
    for k in range(9):
        a = 2 * math.pi * k / 9
        d = group(None, 760 + math.cos(a) * 300, 560 + math.sin(a) * 300)
        shape(smooth([(0, -40, "k"), (26, 0), (16, 26), (-16, 26), (-26, 0)]), "#7fd0f5", INK, 6, d)
        pop(d, 0.3 + k * 0.12)
    tv = Person(None, 1500, 1060, 0.62, arms="hip|thumbs", eyes="happy", mouth="grin", **TRAVELER)


def s_bidet():
    S.jp_bathroom()
    b = A.bidet(None, 820, 960, 1.4, spray=True)
    fl = flag(None, 1360, 560, ("#009246", "#ffffff", "#ce2b37"), 1.4)
    t = S.label_tag("BIDET  (Italy)", 960, 140, size=70, fill="#fff8e8")
    pop(t, 0.1)
    pop(b, 0.0)


def s_lota():
    S.jp_bathroom()
    hs = A.hand_shower(None, 600, 700, 1.6, -20)
    lt = A.lota(None, 1300, 900, 1.6)
    pop(hs, 0.0)
    pop(lt, wt("jugs") if wt("jugs") > 0.3 else 1.0)
    for (lab, x_, w) in (("India", 600, "India"), ("Middle East", 1300, "Middle")):
        t = S.label_tag(lab, x_, 160, size=70, fill="#fff8e8")
        pop(t, wt(w) if wt(w) > 0.3 else 1.6)


def s_japan():
    S.jp_bathroom()
    photo("washlet", 520, 450, 700, caption="a real Japanese toilet panel", t=0.0)
    pn = A.jp_panel(None, 1380, 430, 0.9)
    pop(pn, wt("buttons") if wt("buttons") > 0.5 else 2.0)
    st = you(1380, 1040, 1.0, eyes="dot", mouth="flat", arms="reach")
    tsp = wt("spray") if wt("spray") > 0.5 else 3.2
    st.set(tsp, eyes="squint", mouth="scream", arms="up")
    for k in range(5):
        jet = stroke(smooth([(1380 + (k - 2) * 20, 1100), (1380 + (k - 2) * 30, 900), (1380 + (k - 2) * 40, 700)], closed=False), "#7fd0f5", 10)
        show(jet, T(tsp))
    lab = S.label_tag("HEATED SEAT!", 520, 940, size=56, fill="#ffd0c8")
    pop(lab, wt("heated") if wt("heated") > 0.5 else 1.4)


def s_journey():
    S.meadow()
    shape(poly([(860, 640), (1060, 640), (1600, 1200), (320, 1200)]), "#d9c08a", INK, 8)
    st = you(960, 980, 0.9, legs="run", arms="flail", eyes="dot", mouth="flat")
    key(st.root, T(0), 960, 1080, s=1.1, ease="lin")
    key(st.root, T(2.7), 960, 720, s=0.4)
    for i, (txt, x_) in enumerate((("STONE AGE", 560), ("ROME", 1360))):
        sg = A.sign(None, x_, 900, txt, 0.7, (-6, 6)[i], size=60)


def s_circle():
    shape(rect(-300, -300, 2520, 1700), "#a6dc7f")
    shape(circle(960, 560, 400), None, "#d9c08a", 90)
    shape(circle(960, 560, 400), None, INK, 4)
    items = [lambda g: A.leaf(g, 0, 0, 0.35), lambda g: A.pebble(g, 0, 0, 0.6), lambda g: A.tersorium(g, 0, 80, 0.35),
             lambda g: A.hygiene_stick(g, 0, 0, 0.45, 30), lambda g: A.corn_cob(g, 0, 0, 0.45, 20),
             lambda g: A.tp_roll(g, 0, 60, 0.5), lambda g: A.lota(g, 0, 60, 0.5), lambda g: (shape(smooth([(0, -40, "k"), (26, 0), (16, 26),
                                                                                                         (-16, 26), (-26, 0)]),
                                                                                                  "#7fd0f5", INK, 6, g))]
    for i, fn in enumerate(items):
        a = -math.pi / 2 + 2 * math.pi * i / len(items)
        g = group(None, 960 + math.cos(a) * 400, 560 + math.sin(a) * 400)
        shape(circle(0, 0, 90), WHITE, INK, 8, g)
        fn(g)
        pop(g, 0.2 + i * 0.25)
    st = group(None, 960, 160)
    Stickman(st, 0, 0, 0.5, legs="run", arms="flail", eyes="dot", mouth="flat")
    for k in range(13):
        a = -math.pi / 2 + 2 * math.pi * k / 12
        key(st, T(k * 0.28), 960 + math.cos(a) * 400, 560 + math.sin(a) * 400 + 20, ease="lin")
    t = text("full circle?", 960, 560, 90, FONT_TITLE, WHITE, INK, 8)
    pop(t, 1.6)


# ------------------------------------------------------------------ ending
def s_final_q():
    S.bathroom(dark=True)
    dim(0.35)
    title_lines(["HOW DID ANCIENT HUMANS", "SURVIVE WITHOUT", "TOILET PAPER?"], 0.0, 300, 120, fills=[WHITE, WHITE, "#ffe066"])


def s_lineup():
    S.stage()
    ws = ["leaves", "stones", "snow", "sponges", "sticks", "corn", "goose"]
    fns = [lambda g: A.leaf(g, 0, -150, 0.6, 10, "mullein"), lambda g: A.pebble(g, 0, -80, 1.0),
           lambda g: A.snowball(g, 0, -90, 0.9, False), lambda g: A.tersorium(g, 0, 0, 0.55, 10),
           lambda g: A.hygiene_stick(g, 0, -120, 0.7, 20), lambda g: A.corn_cob(g, 0, -150, 0.6, 10),
           lambda g: A.goose(g, -20, 0, 0.55, "angry")]
    for i, (w, fn) in enumerate(zip(ws, fns)):
        x_ = 150 + i * 270
        A.podium(None, x_, 1000, 0.8, 0 if i < 6 else 1, 240)
        g = group(None, x_, 1000 - 120 * 0.8)
        fn(g)
        pop(g, wt(w) if wt(w) > 0.0 else 0.4 + i * 0.6)
        t = text(w.upper(), x_, 1040, 44, FONT_TITLE, WHITE, INK, 4)
        pop(t, wt(w) if wt(w) > 0.0 else 0.4 + i * 0.6)
    t = S.label_tag("one very unlucky goose", 1600, 360, size=54, fill="#ffd0c8", rot=4)
    pop(t, wt("unlucky") if wt("unlucky") > 0.5 else 6.0)


def s_fine():
    S.meadow()
    cr = crowd()
    gr = grug(960, 1060, 0.62, arms="thumbs|hip", eyes="happy", mouth="grin")
    talk(gr, 0, 2.4)
    for i, p in enumerate(cr):
        hop(p.root, 0.3 + i * 0.1, 30, 0.35)
    t = text("they did fine.", 960, 150, 110, FONT_TITLE, WHITE, INK, 9)
    pop(t, wt("fine") if wt("fine") > 0.5 else 1.4)


def s_back():
    S.bathroom()
    A.toilet(None, 900, 1000, 1.0)
    A.tp_holder(None, 1340, 470, 1.0, "empty")
    st = you(870, 640 + 130, 1.3, legs="sit", arms="hips", eyes="half" if False else "dot", mouth="frown")
    st.set(wt("paper") if wt("paper") > 0.5 else 1.8, eyes="worried", mouth="wobble", arms="face")
    t = text("STILL NO PAPER", 960, 140, 100, FONT_TITLE, WHITE, INK, 9)
    pop(t, wt("Still") if wt("Still") > 0.5 else 1.6)


def s_gift():
    S.bathroom()
    A.toilet(None, 520, 1000, 0.9)
    st = you(500, 640 + 115 + 36, 1.15, legs="sit", arms="hips", eyes="dot", mouth="flat")
    pr = A.portal_ring(None, 1350, 1010, 0.9)
    gr = grug(1350, 1030, 0.66, arms="hip|sign", eyes="happy", mouth="grin")
    slide(gr.root, 0.0, 0, 500, 0.4)
    A.tersorium(gr.root, *hand_pos("sign", 1), 1.6, 0)
    talk(gr, 0, 2.8)
    A.holy_glow(None, 1350 + 330 * 0.66, 1030 - 1000 * 0.66, 160, "#fff3a6", 12, 0.5)
    st.set(1.4, eyes="wide", mouth="o")


def s_used_little():
    S.bathroom()
    tr = A.tersorium(None, 760, 1100, 2.2, 6, wet=True)
    for k in range(4):
        d = group(None, 760 + (k - 1.5) * 50, 360)
        shape(smooth([(0, -24, "k"), (12, 0), (6, 14), (-6, 14), (-12, 0)]), "#7fd0f5", INK, 4, d)
        key(d, T(0.2 + k * 0.3), 760 + (k - 1.5) * 50, 360, ease="in")
        key(d, T(0.9 + k * 0.3), 760 + (k - 1.5) * 50, 1100)
    st = you(1500, 1000, 1.3, eyes="wide", mouth="scream", arms="face")
    tg = S.label_tag("slightly used", 760, 160, size=64, fill="#ffe066", rot=-6)
    pop(tg, 0.2)
    shake(T(0.6), T(1.0), 10)


def s_subscribe():
    S.bathroom()
    gr = grug(1300, 1060, 0.66, arms="hold|wave", eyes="happy", mouth="grin")
    gs = A.goose(gr.root, -150, -250, 0.75, "angry", flip=True)
    talk(gr, 0, 3.6)
    sb = sub_button(None, 600, 520, 1.1)
    pop(sb, wt("Subscribe") if wt("Subscribe") >= 0 else 0.1)
    st = you(480, 1000, 1.0, eyes="dead", mouth="o", arms="up")
    key(st.root, T(3.0), rot=0, ease="in")
    key(st.root, T(3.6), rot=-80)
    show(gs, None, T(wt("goose", 2.0) if wt("goose", 2.0) > 2.0 else 3.4))
    gs2 = A.goose(gr.root, -150, -250, 0.75, "angry", flip=True, honk=True)
    show(gs2, T(wt("goose", 2.0) if wt("goose", 2.0) > 2.0 else 3.4))
    b = S.burst(None, 1500, 220, "HONK!", 1.0, 8, "#ffe066", INK, 110)
    pop(b, wt("goose", 2.0) + 0.6 if wt("goose", 2.0) > 2.0 else 4.0)
