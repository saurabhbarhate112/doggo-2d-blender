"""LEVEL 2 Greece + LEVEL 3 Rome   1:21 - 3:39"""
from .common import *

TOGA = dict(outfit="toga", color="#f7f3ea", color2="#c43a3a", hat="laurel", hair="short", chubby=True)
GREEK = dict(outfit="chiton", color="#f2ead8", color2="#3a6bd9", hair="curly", hair_col="#d9d2c3", beard="long", beard_col="#e9e4da")


def note(parent, x, y, s=1.0, col=WHITE):
    g = group(parent, x, y, s=s)
    shape(ellipse(0, 0, 22, 17, rot=-20), col, INK, 5, g)
    stroke(line((18, -6), (18, -90)), INK, 7, g)
    shape(poly([(18, -90), (52, -66), (48, -50), (18, -70)]), col, INK, 4, g)
    return g


def bubble(parent, x, y, w=360, h=200, tail=(-80, 150), txt=None, size=56, col=WHITE):
    g = group(parent, x, y)
    shape(rrect(-w / 2, -h / 2, w, h, 50), col, INK, 9, g)
    shape(poly([(-40, h / 2 - 12), (40, h / 2 - 12), (tail[0], tail[1])]), col, None, 0, g)
    stroke(poly([(-40, h / 2 - 6), (tail[0], tail[1]), (40, h / 2 - 6)], closed=False), INK, 9, g)
    if txt:
        text(txt, 0, 0, size, FONT_TITLE, INK, parent=g)
    return g


def ruler(parent, x, y, s=1.0, rot=0):
    g = group(parent, x, y, rot=rot, s=s)
    shape(rect(-180, -30, 360, 60), "#ffd23a", INK, 8, g)
    for k in range(13):
        stroke(line((-160 + k * 26.6, -30), (-160 + k * 26.6, -10 if k % 2 else 4)), INK, 4, g)
    return g


def medal(parent, x, y, s=1.0):
    g = group(parent, x, y, s=s)
    shape(poly([(-30, -90), (-6, -90), (10, 0), (-14, 0)]), "#3a6bd9", INK, 5, g)
    shape(poly([(30, -90), (6, -90), (-10, 0), (14, 0)]), "#e8302a", INK, 5, g)
    shape(circle(0, 26, 36), "#f2c230", INK, 6, g)
    text("1", 0, 26, 40, FONT_TITLE, INK, parent=g)
    return g


def fresco(parent, x, y, w, h, name, build, cap=None):
    """painted panel: ochre wall frame, figure built by build(g) inside, Greek-style name label"""
    g = group(parent, x, y)
    shape(rect(-w / 2 - 16, -h / 2 - 16, w + 32, h + 32), "#8a2a1f", INK, 9, g)
    shape(rect(-w / 2, -h / 2, w, h), "#e9c99a", None, 0, g)
    with clipping(("rect", x - w / 2, y - h / 2, x + w / 2, y + h / 2)):
        build(g)
    text(name, 0, -h / 2 + 40, 44, FONT_TITLE, "#8a2a1f", parent=g)
    if cap:
        S.label_tag(cap, 0, h / 2 + 70, g, size=44, fill="#fff8e8")
    return g


def sit_romans(bench_x=960, seat_y=520, xs=(560, 1360), s=0.5, eyes="side"):
    out = []
    for i, x_ in enumerate(xs):
        p = Person(None, x_, seat_y + 220 * s, s, legs="sit", arms="rest" if i else "rest", eyes=eyes, mouth="smile",
                   flip=(x_ > bench_x), color2=("#c43a3a", "#3a6bd9")[i % 2], **{k: v for k, v in TOGA.items() if k != "color2"})
        out.append(p)
    return out


# ------------------------------------------------------------------ LEVEL 2 Greece
def s_l2_card():
    S.greece()
    card = S.level_card(2, "ANCIENT GREECE")
    pop(card, 0.0)
    icons = []
    g1 = group(None, 520, 560)
    Person(g1, 0, 120, 0.3, arms="hip|think", **GREEK)
    text("philosophy", 0, 190, 50, FONT_HAND, INK, parent=g1)
    g2 = group(None, 960, 560)
    shape(smooth([(-90, 100), (-110, -20), (-60, -90), (60, -90), (110, -20), (90, 100)]), A.TERRA, INK, 9, g2)
    shape(ellipse(0, -90, 60, 14), "#2a221c", INK, 6, g2)
    for k in range(3):
        A.pebble(g2, -30 + k * 30, -110 - k * 18, 0.28, seed=k)
    text("democracy", 0, 190, 50, FONT_HAND, INK, parent=g2)
    g3 = group(None, 1400, 560)
    A.pebble(g3, 0, 0, 1.4, face={"eyes": "happy", "mouth": "smile"})
    A.sparkle4(g3, 90, -80, 30)
    text("wiping rocks", 0, 190, 50, FONT_HAND, INK, parent=g3)
    for g_, w in ((g1, "philosophy"), (g2, "democracy"), (g3, "rocks")):
        pop(g_, wt(w))
    st = you(170, 1040, 0.9, eyes="wide", mouth="o", arms="down")
    key(st.root, T(0), 170, -200, ease="in")
    key(st.root, T(0.4), 170, 1040)


def s_pessoi():
    S.greece(temple=False)
    shape(rrect(560, 560, 800, 240, 60), "#7a3fd2", INK, 10)
    for k in range(6):
        stroke(line((620 + k * 130, 580), (640 + k * 130, 780)), "#6630b8", 6)
    for i in range(3):
        A.pebble(None, 700 + i * 120, 600, 0.75, seed=i + 2, col=("#a9adb8", "#c9b89a", "#9ca3a0")[i])
    for i in range(2):
        A.shard(None, 1090 + i * 140, 600, 0.9, 10 - i * 30, seed=i + 4)
    title_lines(["PESSOI"], 0.1, 170, 140)
    sub = text("pebbles & bits of broken pottery", 960, 300, 56, FONT_HAND, INK)
    pop(sub, 0.6)
    A.holy_glow(None, 960, 600, 200, "#fff3a6", 12, 0.35)
    st = you(1600, 1040, 1.05, eyes="side", mouth="flat", arms="down")


def s_saying():
    S.greece()
    tab = group(None, 860, 520)
    shape(rect(-480, -280, 960, 560), MARBLE_C(), INK, 12, tab)
    shape(rect(-450, -250, 900, 500), None, "#cfc6b2", 6, tab)
    for i, ln in enumerate(("THREE STONES", "ARE ENOUGH", "TO WIPE.")):
        text(ln, 0, -150 + i * 130, 108, FONT_TITLE, "#6b5f4a", parent=tab)
    pop(tab, 0.0)
    q = text("- an old Greek saying", 860, 870, 58, FONT_HAND, INK)
    pop(q, 0.6)
    ph = Person(None, 1620, 1050, 0.6, arms="hip|up", eyes="closed", mouth="smile", **GREEK)
    talk(ph, 0, 4.4, open_="open", closed="smile")


def MARBLE_C():
    return "#f3efe6"


def s_three():
    S.greece(temple=False)
    stones = []
    for i in range(4):
        g = group(None, 360 + i * 400, 560)
        A.pebble(g, 0, 0, 1.3, seed=i + 1)
        text(str(i + 1), 0, 200, 110, FONT_TITLE, WHITE, INK, 9, g)
        stones.append(g)
    pop_seq(stones[:3], 0.0, 0.18)
    pop(stones[3], wt("four"))
    x2 = S.xmark(None, 760, 560, 130)
    pop(x2, wt("two"), d=0.12, k=1.6, ease="out")
    x4 = S.xmark(None, 1560, 560, 130)
    pop(x4, wt("four") + 0.25, d=0.12, k=1.6, ease="out")
    c = S.check(None, 1160, 560, 110)
    pop(c, wt("two") + 0.3)


def s_precise():
    S.greece()
    ph = Person(None, 760, 1060, 0.7, arms="hold", eyes="squint", brows="worried", mouth="flat", **GREEK)
    A.pebble(ph.root, 0, -360, 0.6)
    ruler(ph.root, 0, -470, 0.9, -4)
    lab = S.label_tag("VERY PRECISE PEOPLE", 1380, 300, size=70, fill="#fff8e8")
    pop(lab, 0.3)
    for k in range(3):
        sp = A.sparkle4(None, 1240 + k * 140, 480 + (k % 2) * 40, 22)
        pop(sp, 0.6 + k * 0.2)


def s_cup():
    shape(rect(-300, -300, 2520, 1700), "#1e1a18")
    A.holy_glow(None, 960, 520, 360, "#ffcf8a", 14, 0.35)
    k = A.kylix(None, 960, 820, 1.9)
    pop(k, 0.0)
    lab = S.label_tag("Greek wine cup, about 500 BC", 960, 140, size=60, fill="#f6e2c0")
    pop(lab, 0.3)
    mg = A.magnifier(None, 1040, 650, 0.9, -20)
    pop(mg, wt("shows") if wt("shows") > 0.5 else 2.6)
    drift(1.0, 1.06, 960, 560, 4.7)


def s_party():
    S.interior(wall="#f0d7a8", band="#1e1a18", floor="#c9a87a")
    for x_ in (420, 1500):
        shape(rrect(x_ - 260, 760, 520, 90, 30), "#a8452f", INK, 9)
    p1 = Person(None, 420, 760 + 220 * 0.5, 0.5, legs="sit", arms="hold|wave", eyes="happy", mouth="grin", **GREEK)
    p2 = Person(None, 1500, 760 + 220 * 0.5, 0.5, legs="sit", arms="hold", eyes="wide", brows="raised", mouth="o", outfit="chiton",
                color="#ffe2b8", color2="#c43a3a", hair="short")
    cup = A.kylix(p2.root, 0, -300, 0.35, True)
    sp = A.splash(None, 1500, 330, 1.0, "#b0304a")
    pop(sp, 0.5, d=0.15)
    p2.set(0.5, mouth="shout", eyes="shock")


def s_doctors():
    S.lab()
    d1 = Person(None, 640, 1060, 0.6, outfit="labcoat", color=WHITE, color2="#bfe3ff", hair="short", arms="hold|think",
                eyes="squint", mouth="flat")
    d2 = Person(None, 1040, 1060, 0.6, outfit="labcoat", color=WHITE, color2="#ffd0c8", hair="bun", hair_col="#8a4a2a",
                arms="hip|hold", eyes="dot", brows="raised", mouth="o")
    A.shard(d1.root, *hand_pos("hold", -1), 0.9)
    A.magnifier(d2.root, 120, -420, 0.8, -30)
    j = A.journal(None, 1540, 520, 1.0, 6)
    pop(j, 0.2)


def s_irritation():
    S.lab()
    d1 = Person(None, 480, 1060, 0.66, outfit="labcoat", color=WHITE, color2="#bfe3ff", hair="short", arms="hip|point",
                eyes="dot", brows="worried", mouth="smile")
    talk(d1, 0, 0.1)
    cb = A.clipboard(None, 1220, 560, 1.2, 4, lines=("pottery", "on butt"), title="FINDINGS")
    pop(cb, 0.2)
    st = A.stamp(None, 1240, 700, "IRRITATION", 1.0, -10, "#e8302a", 80)
    pop(st, wt("irritation", 3.0), d=0.12, k=1.6, ease="out")


def s_hemorrhoids():
    S.lab()
    st = you(560, 1000, 1.35, eyes="squint", mouth="grit", arms="face")
    jiggle(st.root, 0, 2.0, 6, 2)
    sp = A.stamp(None, 1240, 520, "HEMORRHOIDS", 1.2, -12, "#e8302a", 90)
    pop(sp, 0.05, d=0.12, k=1.7, ease="out")
    shake(T(0.15), T(0.6), 14)


def s_brave():
    S.lab()
    for i, x_ in enumerate((560, 960)):
        d = Person(None, x_, 1060, 0.6, outfit="labcoat", color=WHITE, color2=("#bfe3ff", "#ffd0c8")[i],
                   hair=("short", "bun")[i], hair_col=("#4a2f1f", "#8a4a2a")[i], arms="hip|fist", eyes="closed", mouth="grin")
        medal(d.root, 0, -400, 1.3)
    gr = grug(1560, 1050, 0.6, arms="clap", eyes="half", brows="smug", mouth="smirk")
    talk(gr, 0, 2.3, open_="open", closed="smirk")
    for k in range(6):
        cf = shape(rect(200 + k * 260, 120 + (k % 3) * 60, 20, 30), ("#ff5a4a", "#3a6bd9", "#ffd23a")[k % 3], None, 0)
        key(cf, T(0), 200 + k * 260, 100 + (k % 3) * 60, rot=0, ease="lin")
        key(cf, T(2.3), 230 + k * 260, 700, rot=400)


def s_rich():
    S.greece()
    p = Person(None, 960, 1060, 0.7, outfit="chiton", color="#7a3fd2", color2="#f2c230", hat="laurel", hair="curly",
               hair_col="#3a2a1f", arms="up", eyes="happy", mouth="grin")
    for k in range(12):
        c = A.coin(None, 960, 500)
        key(c, T(0), 960 + (k - 6) * 20, 600, ease="out")
        key(c, T(1.0), 960 + (k - 6) * 120, 250 + (k % 3) * 120)


def s_comedy():
    S.theater()
    actor = Person(None, 960, 860, 0.62, outfit="chiton", color="#7a3fd2", color2="#f2c230", hair="curly", hair_col="#3a2a1f",
                   arms="up", eyes="happy", mouth="grin")
    talk(actor, 0, 6.0, open_="laugh", closed="grin")
    lab = S.label_tag("a Greek comedy (Aristophanes)", 960, 120, size=56, fill="#fff8e8")
    pop(lab, 0.2)
    tst = wt("stones")
    for k in range(3):
        pb = A.pebble(None, 960, 500, 0.5, seed=k)
        show(pb, T(tst))
        key(pb, T(tst), 960 + (k - 1) * 40, 420, ease="out")
        key(pb, T(tst + 0.9), 300 + k * 650, -100)
    bb = bubble(None, 1450, 360, 420, 200, (-160, 150), "NO MORE ROCKS!", 52)
    pop(bb, tst)
    for k in range(12):
        hx = 80 + k * 160
        shape(circle(hx, 1030 + (k % 2) * 20, 70), "#2a2230", None, 0)


def s_garlic():
    S.stage()
    shape(rrect(760, 720, 400, 120, 40), "#7a3fd2", INK, 9)
    A.holy_glow(None, 960, 560, 260, "#fff3a6", 14, 0.5)
    g = A.garlic(None, 960, 600, 1.4)
    pop(g, 0.0)
    t = text("GARLIC", 960, 190, 160, FONT_TITLE, WHITE, INK, 13)
    pop(t, wt("garlic") if wt("garlic") > 0.2 else 0.4)


def s_flex():
    S.greece()
    p = Person(None, 720, 1060, 0.72, outfit="chiton", color="#7a3fd2", color2="#f2c230", hat="laurel", hair="curly",
               hair_col="#3a2a1f", arms="fist|sign", eyes="half", brows="smug", mouth="smirk")
    gl = group(p.root, 0, -690)
    shape(rrect(-140, -30, 120, 64, 20), INK, None, 0, gl)
    shape(rrect(20, -30, 120, 64, 20), INK, None, 0, gl)
    stroke(line((-30, -10), (30, -10)), INK, 12, gl)
    hx, hy = hand_pos("sign", 1)
    A.garlic(p.root, hx, hy - 130, 0.8)
    A.stink(p.root, hx, hy - 330, 1.4)
    st = you(1460, 1000, 1.2, eyes="squint", mouth="wobble", arms="face")
    t = S.burst(None, 1300, 260, "FLEX", 1.1, 8, "#ffe066", INK, 120)
    pop(t, wt("flex") if wt("flex") > 0.1 else 0.6)


def s_champions():
    S.greece()
    A.podium(None, 620, 1000, 1.2, 1, 300)
    p = Person(None, 620, 1000 - 260 * 1.2, 0.5, arms="sign|hip", eyes="dot", mouth="grin", **GREEK)
    tr = A.trophy(p.root, *hand_pos("sign", 1), 1.0, "WEIRD")
    lab = S.label_tag("CHAMPIONS OF WEIRD?", 620, 150, size=60, fill="#fff8e8")
    pop(lab, 0.1)
    meter([("COMFORT", 2), ("DANGER", "pottery")], 0.4, 1400, 560, 0.9)
    p.set(1.6, eyes="wide", mouth="o")


def s_neighbors():
    S.parchment()
    gr_ = group(None, 1330, 640)
    shape(smooth([(-120, -160), (40, -200), (140, -120), (80, 0), (140, 80), (40, 150), (-40, 60), (-120, 120), (-160, 0)]), "#c9e3a6", INK, 9, gr_)
    text("GREECE", 0, 250, 60, FONT_TITLE, INK, parent=gr_)
    it = group(None, 640, 520)
    shape(smooth([(-250, -300), (-120, -330), (60, -330), (40, -250), (10, -200), (60, -140), (130, -70), (210, -10), (280, 40),
                  (330, 90, "k"), (300, 120), (250, 100), (210, 110), (190, 160), (210, 230), (190, 290, "k"), (150, 300), (130, 250),
                  (110, 190), (60, 130), (-10, 60), (-90, -10), (-150, -90), (-190, -170), (-230, -230)]), "#c9e3a6", INK, 9, it)
    shape(blob(140, 370, 50, seed=3, n=6, jit=0.2), "#c9e3a6", INK, 8, it)
    text("ROME", 40, -10, 60, FONT_TITLE, INK, parent=it)
    tr = A.trophy(None, 1330, 560, 0.5, "WEIRD")
    move(tr, 0.3, 1.4, 700, 420)
    arc = stroke(smooth([(1260, 520), (1000, 360), (760, 420)], closed=False), "#c43a3a", 12)
    pop(arc, 0.2)
    r = Person(None, 420, 1060, 0.45, arms="up", eyes="happy", mouth="grin", **TOGA)
    pop(r.root, 1.4)


# ------------------------------------------------------------------ LEVEL 3 Rome
def s_l3_card():
    S.rome_city()
    card = S.level_card(3, "ANCIENT ROME")
    pop(card, 0.0)
    st = you(1500, 1040, 1.0, eyes="wide", mouth="smile", arms="up")
    key(st.root, T(0), 1500, -200, ease="in")
    key(st.root, T(0.4), 1500, 1040)


def s_latrine():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1700, 7, 1.0)
    gr = grug(300, 1060, 0.55, arms="hip|sign", eyes="dot", mouth="grin")
    hx, hy = hand_pos("sign", 1)
    fl = group(gr.root, hx, hy)
    tube([(0, 160), (0, -260)], "#8a5a32", 16, fl, lw=6)
    shape(poly([(0, -260), (190, -220), (0, -160)]), "#e8302a", INK, 8, fl)
    talk(gr, 0, 2.5)
    lab = S.label_tag("PUBLIC TOILET", 1100, 250, size=80, fill="#fff8e8")
    pop(lab, wt("public") if wt("public") > 0.2 else 0.8)


def s_bench():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 2600, 9, 1.0)
    cam(T(0), 600, 620, 1.35, ease="inout")
    cam(T(2.4), 1320, 620, 1.35)
    for k in range(5):
        tg = S.label_tag("hole", 160 + k * 290, 420, size=40)
        pop(tg, 0.3 + k * 0.35)


def s_ostia():
    S.rome_latrine_room()
    dim(0.25)
    photo("ostia_latrine", 760, 500, 1040, caption="OSTIA, ITALY", t=0.0)
    t = S.burst(None, 1560, 760, "20 SEATS!", 1.0, 8, "#ffe066", INK, 100)
    pop(t, wt("20") if wt("20") > 0.3 else 1.4)


def s_no_walls():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1700, 7, 1.0)
    t1 = text("NO WALLS!", 620, 300, 130, FONT_TITLE, WHITE, INK, 11, rot=-6)
    t2 = text("NO DOORS!", 1320, 380, 130, FONT_TITLE, "#ffe066", INK, 11, rot=6)
    pop(t1, 0.0)
    pop(t2, wt("doors") if wt("doors") > 0.2 else 0.9)
    for x_ in (480, 960, 1440):
        stroke(line((x_, 330), (x_, 560)), "#c43a3a", 8, alpha=0.6)


def s_strangers():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1900, 5, 1.0)
    rs = sit_romans(960, 560, (560, 1360), 0.62)
    st = you(960, 560 + 100 * 1.1, 1.1, legs="sit", arms="hips", eyes="side", mouth="flat")
    for k in range(3):
        A.sweat(None, 1030 + k * 30, 260 + k * 40, 1.0)
    st.set(1.5, eyes="worried", mouth="wobble")
    for i, (x_, y_) in enumerate(((680, 230), (1240, 230))):
        dl = stroke(smooth([(x_, y_), ((x_ + 960) / 2, y_ - 60), (960, 290)], closed=False), "#e8302a", 6)
        pop(dl, wt("eye") if wt("eye") > 0.3 else 2.6)
    cnt = S.label_tag("+ 19 STRANGERS", 960, 90, size=70, fill="#fff8e8")
    pop(cnt, wt("19") if wt("19") > 0.2 else 0.9)
    ec = S.burst(None, 1560, 120, "EYE CONTACT", 0.8, 8, "#ff9ad0", INK, 70)
    pop(ec, wt("eye") if wt("eye") > 0.3 else 2.6)


def s_chatted():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1900, 5, 1.0)
    rs = sit_romans(960, 560, (420, 1500), 0.62, eyes="dot")
    st = you(960, 560 + 100 * 1.1, 1.1, legs="sit", arms="hips", eyes="side", mouth="flat")
    for p in rs:
        talk(p, 0, 5.5, open_="open", closed="smile")
    b1 = bubble(None, 420, 170, 330, 170, (40, 140), "blah blah", 50)
    pop(b1, 0.1)
    b2 = group(None, 1500, 170)
    shape(rrect(-200, -90, 400, 180, 50), WHITE, INK, 9, b2)
    A.scroll(b2, -70, 0, 0.32, 0, "DEAL")
    shape(circle(80, 0, 40), "#f6cfae", INK, 6, b2)
    shape(circle(120, 0, 40), "#e5b08a", INK, 6, b2)
    pop(b2, wt("business") if wt("business") > 0.5 else 1.6)
    inv = A.paper_sheet(None, 960, 240, 300, 200, -8, "#fff1f6", 0, False, "DINNER?", 54, "#c43a3a")
    pop(inv, wt("dinner") if wt("dinner") > 0.5 else 3.5)
    st.set(wt("dinner") if wt("dinner") > 0.5 else 3.5, eyes="wide", mouth="o")


def s_channel():
    shape(rect(-300, -300, 2520, 1700), "#f6ecd6")
    title_lines(["HOW IT WORKED"], 0.0, 90, 90)
    shape(rect(-300, 760, 2520, 30), "#cfc3ab", INK, 8)
    shape(rect(160, 790, 1300, 260), "#3a332c", INK, 9)
    shape(rect(160, 960, 1300, 90), "#5a6a3a", None, 0)
    for k in range(4):
        ar = group(None, 300 + k * 300, 1000)
        shape(poly([(-30, -18), (24, 0), (-30, 18)]), "#cfe58a", INK, 4, ar)
        key(ar, T(0), 260 + k * 300, 1000, ease="lin")
        key(ar, T(2.9), 380 + k * 300, 1000)
    shape(rect(300, 430, 820, 330), "#e9e2d2", INK, 10)
    for k in range(4):
        stroke(line((340 + k * 200, 450), (380 + k * 200, 740)), "#d9d2c3", 5)
    shape(rect(260, 390, 900, 60), "#f3efe6", INK, 10)
    shape(rect(640, 390, 160, 60), "#2a221c", INK, 6)
    shape(rect(660, 450, 120, 340), "#2a221c", None, 0)
    shape(rect(1160, 728, 420, 46), "#7fd0f5", INK, 8)
    for k in range(3):
        ar = group(None, 1250 + k * 110, 751)
        shape(poly([(-22, -13), (18, 0), (-22, 13)]), WHITE, INK, 4, ar)
        key(ar, T(0), 1220 + k * 110, 751, ease="lin")
        key(ar, T(2.9), 1300 + k * 110, 751)
    A.tersorium(None, 1400, 744, 0.55, -40, wet=True)
    st = you(720, 390 + 100 * 1.0, 1.0, legs="sit", arms="hips", eyes="dot", mouth="flat")
    for (lab, x_, y_, tt) in (("SEAT", 420, 320, 0.2), ("SEWER", 820, 880, 0.5), ("WATER CHANNEL", 1430, 600, wt("channel") if wt("channel") > 0.3 else 1.6)):
        t = S.label_tag(lab, x_, y_, size=58, fill="#fff8e8")
        pop(t, tt)


def s_tersorium():
    S.rome_latrine_room()
    dim(0.45)
    A.holy_glow(None, 760, 520, 330, "#fff3a6", 16, 0.6)
    tr = A.tersorium(None, 760, 900, 1.25, 8)
    pop(tr, wt("tersorium") if wt("tersorium") > 0.3 else 0.8)
    t = title_lines(["THE TERSORIUM"], wt("tersorium") if wt("tersorium") > 0.3 else 0.8, 110, 120)
    sub = text("(a sea sponge on a stick)", 960, 230, 56, FONT_HAND, WHITE)
    pop(sub, wt("sponge") if wt("sponge") > 0.3 else 2.6)
    photo("tersorium", 1450, 640, 620, caption="replica", t=wt("stick") if wt("stick") > 0.3 else 3.4)
    for k in range(4):
        n = note(None, 520 + k * 140, 330 + (k % 2) * 60, 1.0, "#fff3a6")
        pop(n, 1.0 + k * 0.25)


def _panel(x, y, num, lab, build, t):
    g = group(None, x, y)
    shape(rrect(-260, -230, 520, 460, 30), "#fff8e8", INK, 9, g)
    shape(circle(-210, -180, 44), "#ff8a5a", INK, 7, g)
    text(str(num), -210, -180, 56, FONT_TITLE, WHITE, parent=g)
    with clipping(("rect", x - 255, y - 225, x + 255, y + 225)):
        build(g)
    text(lab, 0, 180, 46, FONT_TITLE, INK, parent=g)
    pop(g, t)
    return g


def s_rinse():
    S.rome_latrine_room()
    dim(0.2)
    t1 = wt("rinse")
    t2 = wt("business")
    t3 = wt("rinse", t2 + 0.1)

    def p1(g):
        shape(rect(-260, 60, 520, 100), "#7fd0f5", None, 0, g)
        A.tersorium(g, 40, 140, 0.45, 30, wet=True)

    def p2(g):
        A.latrine_bench(g, 0, 240, 600, 1, 0.6, water=False)
        Stickman(g, 0, 60, 0.55, legs="sit", arms="hips", eyes="closed", mouth="flat")
        shape(rrect(-120, 0, 240, 60, 10), INK, None, 0, g)
        text("CENSORED", 0, 30, 32, FONT_SANS, WHITE, parent=g)

    def p3(g):
        shape(rect(-260, 60, 520, 100), "#7fd0f5", None, 0, g)
        A.tersorium(g, -30, 140, 0.45, -30, wet=True)
        A.splash(g, 0, 70, 0.5)

    _panel(380, 540, 1, "RINSE", p1, t1)
    _panel(960, 540, 2, "DO YOUR BUSINESS", p2, t2)
    _panel(1540, 540, 3, "RINSE AGAIN", p3, t3)


def s_next_person():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1900, 5, 1.0)
    tr = A.tersorium(None, 1040, 846, 0.8, -30, wet=True)
    st = you(560, 560 + 100 * 1.1, 1.1, legs="sit", arms="face", eyes="wide", mouth="scream")
    hand = group(None, 1700, 200)
    SK = "#e5b08a"
    tube([(600, -500), (300, 0), (40, 300)], SK, 150, hand, lw=12)
    shape(smooth([(-60, 230), (60, 220), (130, 320), (90, 430), (-40, 440), (-110, 340)]), SK, INK, 12, hand)
    for k, (fx_, fy_) in enumerate(((-90, 420), (-40, 450), (10, 455), (60, 440))):
        tube([(fx_ + 10, fy_ - 30), (fx_ - 10, fy_ + 70)], SK, 36, hand, lw=10)
    tube([(110, 330), (60, 420)], SK, 40, hand, lw=10)
    shape(smooth([(-60, 230), (60, 220), (130, 320), (90, 430), (-40, 440), (-110, 340)]), SK, None, 0, hand)
    key(hand, T(0), 2200, -300, ease="out")
    key(hand, T(1.4), 1100, 160)
    t = S.burst(None, 1500, 160, "NEXT!", 1.0, 8, "#ffe066", INK, 110)
    pop(t, 1.3)


def s_historians():
    S.study()
    for i, (x_, txt, col) in enumerate(((560, "SHARED?", "#ffd0c8"), (1360, "TOILET BRUSH?", "#d6f0ff"))):
        shape(rect(x_ - 150, 760, 300, 300), "#6b4a2f", INK, 9)
        p = Person(None, x_, 1060, 0.55, outfit="tweed", color=("#8a6a3a", "#6a7a8a")[i], color2=WHITE, hair=("bald", "short")[i],
                   hair_col=("#bbbbbb", "#3a2a1f")[i], beard=("full", "none")[i], beard_col="#bbbbbb", arms=("hip|point", "point|hip")[i],
                   flip=(i == 1), eyes="angry", brows="angry", mouth="shout")
        sg = S.label_tag(txt, x_, 220, size=64, fill=col, rot=(-5, 5)[i])
        pop(sg, 0.3 + i * 0.8)
    b = S.burst(None, 960, 480, "VS", 0.9, 0, "#ff5a4a", WHITE, 110)
    pop(b, 1.0)


def s_shared():
    S.rome_latrine_room()
    dim(0.2)
    tr = A.tersorium(None, 960, 960, 1.4, 0)
    face = group(None, 960, 455)
    fk = dict(L=(-30, 0), R=(30, 0), er=12, by=26, bw=18, M=(0, 36), mw=26, lw=7)
    from doggo.hosts import face_part
    for slot, v in (("eyes", "wide"), ("brows", "worried"), ("mouth", "wobble")):
        face_part(slot, v, face, fk)
    for k in range(3):
        A.sweat(None, 1060 + k * 25, 380 + k * 30, 1.0)
    t1 = S.label_tag("SHARED?", 520, 360, size=90, fill="#ffd0c8", rot=-6)
    t2 = S.label_tag("FOR BUTTS?", 1420, 520, size=90, fill="#d6f0ff", rot=6)
    pop(t1, 0.1)
    pop(t2, wt("butts") if wt("butts") > 0.3 else 1.5)


def s_brush():
    S.rome_latrine_room()
    A.latrine_bench(None, 760, 860, 1100, 3, 1.0, water=False)
    tr = A.tersorium(None, 900, 640, 0.9, -150)
    for k in range(8):
        key(tr, T(k * 0.25), 860 + (k % 2) * 80, 640, ease="inout")
    news = group(None, 1480, 520, rot=6)
    shape(rect(-300, -260, 600, 520), "#ecebe4", INK, 9, news)
    text("ROMA DAILY", 0, -210, 50, FONT_TITLE, INK, parent=news)
    stroke(line((-270, -170), (270, -170)), INK, 5, news)
    text("SPONGE", 0, -100, 90, FONT_TITLE, "#c43a3a", parent=news)
    text("SCANDAL!", 0, -10, 90, FONT_TITLE, "#c43a3a", parent=news)
    A.tersorium(news, -150, 230, 0.4, 10)
    for k in range(5):
        stroke(line((-60, 80 + k * 34), (260, 80 + k * 34)), "#9b9a92", 7, news)
    tr_ = wt("reputation") if wt("reputation") > 0.5 else 3.2
    pop(news, tr_)
    for k in range(4):
        fl = fx.starburst(None, 1200 + k * 180, 260 + (k % 2) * 300, 0.35, seed=k) if hasattr(fx, "starburst") else None
        if fl:
            show(fl, T(tr_ + 0.1 + k * 0.15), T(tr_ + 0.3 + k * 0.15))


def s_scariest():
    S.rome_latrine_room()
    shape(rect(-300, -300, 2520, 1700), "#000000", alpha=0.55)
    shape(ellipse(960, 640, 420, 150), "#0d0b09", INK, 12)
    for (dx, c) in ((-90, "#ffe066"), (60, "#ff5a4a"), (190, "#ffe066")):
        for sd in (-1, 1):
            e = shape(circle(960 + dx + sd * 18, 650, 10), c, None, 0)
            pop(e, 0.4 + (dx + 90) / 400)
    st = you(1600, 1050, 1.2, eyes="wide", mouth="wobble", arms="face")
    jiggle(st.root, 0, 2.6, 4, 2)


def s_sewer():
    S.rome_latrine_room()
    S.sewer(None, 380)
    A.latrine_bench(None, 960, 380, 1800, 6, 1.0, water=False)
    crit = [A.rat(None, 520, 1020, 0.7, toga=False, wave=False), A.snake(None, 1000, 1000, 0.9),
            A.spider(None, 1460, 820, 0.9, thread=250)]
    for i, (c, w) in enumerate(zip(crit, ("rats", "snakes", "spiders"))):
        pop(c, wt(w))
        lab = S.label_tag(w.upper(), (520, 1000, 1460)[i], 640 if i < 2 else 560, size=50, fill="#ffe066")
        pop(lab, wt(w) + 0.1)


def s_hello():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1900, 5, 1.0)
    st = you(760, 560 + 100 * 1.1, 1.1, legs="sit", arms="hips", eyes="dot", mouth="flat")
    rt = A.rat(None, 1150, 600, 0.75, toga=True, wave=True)
    key(rt, T(0), 1150, 760, ease="back")
    key(rt, T(0.6), 1150, 600)
    show(rt, T(0.3))
    bb = bubble(None, 1450, 250, 360, 170, (-140, 140), "HELLO!", 64)
    pop(bb, 0.9)
    st.set(0.8, eyes="wide", mouth="scream", arms="up")
    hop(st.root, 0.8, 220, 0.5)
    shake(T(0.8), T(1.2), 10)


def s_fire():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1900, 5, 1.0)
    p = Person(None, 960, 560 + 220 * 0.62, 0.62, legs="sit", arms="up", eyes="dot", mouth="smile", **{k: v for k, v in TOGA.items()})
    fl = A.flame(None, 960, 600, 1.4)
    pop(fl, 0.4, d=0.15, k=0.2, ease="out")
    p.set(0.45, eyes="shock", mouth="shout")
    hop(p.root, 0.45, 160, 0.5)
    for k in range(3):
        sm = shape(circle(900 + k * 60, 300, 50), "#5a5a5a", None, 0, alpha=0.6)
        show(sm, T(0.9))
        key(sm, T(0.9), 900 + k * 60, 320, ease="lin")
        key(sm, T(3.4), 900 + k * 80, 80)
    b = S.burst(None, 1450, 260, "WHOOMPH!", 1.0, 8, "#ff7a1e", WHITE, 100)
    pop(b, 0.45)
    shake(T(0.45), T(1.0), 16)


def s_fortuna():
    S.rome_latrine_room()
    A.fortuna(None, 960, 900, 1.3)
    for i, x_ in enumerate((480, 1440)):
        p = Person(None, x_, 1060, 0.55, arms="pray", eyes="closed", mouth="flat", flip=(i == 1), **TOGA)
    lab = S.label_tag("FORTUNA, goddess of luck", 960, 140, size=64, fill="#fff8e8")
    pop(lab, wt("Fortuna") if wt("Fortuna") > 0.3 else 1.8)
    A.holy_glow(None, 960, 420, 240, "#fff3a6", 12, 0.35)


def s_luck():
    S.rome_latrine_room()
    A.latrine_bench(None, 960, 860, 1600, 5, 1.0)
    st = you(960, 560 + 100 * 1.2, 1.2, legs="sit", arms="pray", eyes="closed", mouth="wobble")
    for k in range(3):
        A.sweat(None, 1040 + k * 30, 250 + k * 40, 1.1)
    cl = A.clover(None, 700, 300, 1.2)
    pop(cl, 0.4)
    t = S.burst(None, 1400, 220, "GOOD LUCK!", 0.9, 6, "#6cc04a", WHITE, 90)
    pop(t, 1.0)


def _sage(g, mood, name):
    p = Person(g, 0, 300, 0.42, outfit="chiton", color="#f2ead8", color2="#3a6bd9", hair="bald", hair_col="#d9d2c3",
               beard="long", beard_col="#e9e4da", **mood)
    return p


def s_painting():
    S.interior(wall="#e9c99a", band="#8a2a1f", floor="#c9a87a", key=False)
    gr = grug(1700, 1060, 0.45, arms="hip|fist", eyes="stars", mouth="grin")
    talk(gr, 0, 0.8)
    t_p = wt("wall") if wt("wall") > 0.3 else 0.8
    fr = []
    for i, (nm, mood) in enumerate((("SOLON", dict(arms="hold", eyes="closed", mouth="smile")),
                                   ("THALES", dict(arms="fist", eyes="squint", mouth="teeth")),
                                   ("CHILON", dict(arms="hip", eyes="side", mouth="o")))):
        f = fresco(None, 360 + i * 520, 470, 400, 520, nm, lambda g, m=mood, n=nm: _sage(g, m, n))
        pop(f, t_p + i * 0.25)
        fr.append(f)
    cap = S.label_tag("wall painting, Ostia (about 100 AD)", 860, 900, size=48, fill="#fff8e8")
    pop(cap, t_p + 0.8)


def _sage_closeup(name, mood, caption, extra=None):
    S.interior(wall="#e9c99a", band="#8a2a1f", floor="#c9a87a", key=False)
    f = fresco(None, 760, 520, 760, 860, name, lambda g: Person(g, 0, 690, 0.9, outfit="chiton", color="#f2ead8", color2="#3a6bd9",
                                                                hair="bald", hair_col="#d9d2c3", beard="long", beard_col="#e9e4da", **mood))
    t = S.label_tag(caption, 1460, 520, size=56, fill="#fff8e8", rot=4)
    pop(t, 0.3)
    return f


def s_solon():
    f = _sage_closeup("SOLON", dict(arms="hold", eyes="closed", mouth="smile"), "rub your belly")
    hands = f
    jiggle(f, 0.3, 2.2, 3, 3)


def s_thales():
    f = _sage_closeup("THALES", dict(arms="fist", eyes="squint", brows="angry", mouth="teeth", skin="#ffb0a0"), "if it's hard, PUSH!")
    jiggle(f, 0.2, 2.4, 6, 2)
    for k in range(3):
        v = stroke(smooth([(540 + k * 40, 180), (560 + k * 40, 160), (550 + k * 40, 140)], closed=False), "#e8302a", 7)


def s_chilon():
    f = _sage_closeup("CHILON", dict(arms="hip", eyes="side", mouth="o"), "how to fart unnoticed")
    tf = wt("fart") if wt("fart") > 0.3 else 1.5
    cl = group(None, 980, 960)
    for (dx, dy, r) in ((0, 0, 40), (40, -20, 30), (-30, -30, 26)):
        shape(circle(dx, dy, r), "#cfe58a", INK, 5, cl, alpha=0.8)
    pop(cl, tf + 0.6)
    n = note(None, 880, 330, 1.2, "#ffffff")
    pop(n, tf)
    for k, x_ in enumerate((1460, 1700)):
        p = Person(None, x_, 1080, 0.32, eyes="side", mouth="smile", arms="rest", flip=True, **TOGA)


def s_wisdom():
    S.interior(wall="#e9c99a", band="#8a2a1f", floor="#c9a87a", key=False)
    for i in range(3):
        p = Person(None, 380 + i * 300, 1060, 0.42, outfit="chiton", color="#f2ead8", color2="#3a6bd9", hair="bald", hair_col="#d9d2c3",
                   beard="long", beard_col="#e9e4da", arms="chest", eyes="closed", mouth="smile")
        key(p.root, T(0.3 + i * 0.1), rot=0, ease="out")
        key(p.root, T(0.7 + i * 0.1), rot=-14)
    meter([("COMFORT", 6), ("HYGIENE", "please don't ask")], 0.5, 1440, 560, 0.85)
    t = text("2,000 YEARS OF WISDOM", 700, 160, 90, FONT_TITLE, WHITE, INK, 8)
    pop(t, 0.0)
