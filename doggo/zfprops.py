"""Props for "Why humans say I'm fine" (clean, rich colours; base + shade + highlight).  Origins noted per prop."""
import math
import random
from .core import *
from .hosts import blob, tube

INK = "#111111"
WHITE = "#ffffff"
PAL = dict(yellow="#ffd84a", pink="#ff6fb1", teal="#2ec4b6", violet="#7c5cff", orange="#ff8a3d", blue="#3d8bfd", red="#ff4a5a",
           green="#5bd36a")


def G(parent, x, y, s=1.0, rot=0, name=None):
    return group(parent, x, y, rot=rot, s=s, name=name)


def crab(parent=None, x=0, y=0, s=1.0, flip=False):
    """red crab (origin = ground centre); returns (group, claw) - claw pivots for snapping"""
    g = G(parent, x, y, (-s if flip else s, s), name="crab")
    for k in range(3):
        for sd in (-1, 1):
            stroke(smooth([(sd * 40, -40 + k * 12), (sd * 90, -50 + k * 18), (sd * 110, -8 + k * 6)], closed=False), INK, 16, g)
            stroke(smooth([(sd * 40, -40 + k * 12), (sd * 90, -50 + k * 18), (sd * 110, -8 + k * 6)], closed=False), "#e8443a", 9, g)
    shape(ellipse(0, -60, 96, 56), "#ff5a4a", INK, 8, g)
    shape(ellipse(-24, -80, 44, 20), "#ff8a7a", None, 0, g)
    for sd in (-1, 1):
        stroke(line((sd * 22, -110), (sd * 30, -150)), INK, 8, g)
        shape(circle(sd * 30, -160, 18), WHITE, INK, 6, g)
        shape(circle(sd * 30 + 4, -158, 7), INK, None, 0, g)
    stroke(smooth([(-20, -40), (0, -32), (20, -40)], closed=False), INK, 6, g)
    claw = G(g, 100, -90)
    tube([(0, 0), (40, -40)], "#e8443a", 18, claw, lw=6)
    shape(smooth([(30, -40), (70, -90), (110, -70), (80, -40)]), "#ff5a4a", INK, 7, claw)
    shape(smooth([(30, -40), (90, -30), (100, -6), (60, -10)]), "#ff5a4a", INK, 7, claw)
    return g, claw


def mic(parent=None, x=0, y=0, s=1.0, rot=0):
    g = G(parent, x, y, s, rot)
    shape(rrect(-14, 0, 28, 150, 10), "#3a3f5c", INK, 6, g)
    shape(circle(0, -10, 42), "#c9ced6", INK, 7, g)
    for k in range(-2, 3):
        stroke(line((k * 14, -44), (k * 14, 24)), "#8f96a8", 4, g)
    shape(rrect(-30, 40, 60, 30, 8), "#ff4a5a", INK, 5, g)
    return g


def jar(parent=None, x=0, y=0, s=1.0, label="FINE", back=False):
    """specimen jar with a trapped speech bubble (origin = base centre)"""
    g = G(parent, x, y, s, name="jar")
    shape(rrect(-150, -380, 300, 380, 50), "#dff3ff", INK, 9, g, alpha=0.6)
    bb = G(g, 0, -230)
    shape(rrect(-100, -50, 200, 100, 40), WHITE, INK, 6, bb)
    shape(poly([(-20, 46), (20, 46), (-30, 80)]), WHITE, INK, 5, bb)
    text(":)", 0, 2, 64, FONT_TITLE, INK, parent=bb)
    shape(rrect(-160, -420, 320, 60, 18), "#ff4a5a", INK, 8, g)
    shape(rrect(-110, -150, 220, 90, 12), WHITE, INK, 6, g)
    text(label, 0, -104, 52 if len(label) < 6 else 40, FONT_TITLE, "#ff4a5a" if back else INK, parent=g)
    stroke(line((-110, -330), (-110, -60)), WHITE, 14, g, alpha=0.7)
    return g


def calendar(parent=None, x=960, y=600, s=1.0):
    """a week strip MON..SUN; returns (group, [slot centres])"""
    g = G(parent, x, y, s, name="calendar")
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    w = 230
    slots = []
    for i, d in enumerate(days):
        cx = (i - 3) * w
        shape(rrect(cx - w / 2 + 8, -260, w - 16, 520, 20), WHITE, INK, 7, g)
        shape(rrect(cx - w / 2 + 8, -260, w - 16, 70, 20), [PAL["pink"], PAL["orange"], PAL["yellow"], PAL["green"], PAL["teal"],
                                                            PAL["blue"], PAL["violet"]][i], INK, 7, g)
        text(d, cx, -224, 44, FONT_TITLE, WHITE, INK, 4, g)
        slots += [(cx, -90), (cx, 110)]
    return g, slots


def mini_bubble(parent, x, y, s=1.0, txt="FINE"):
    g = G(parent, x, y, s)
    shape(rrect(-90, -42, 180, 84, 34), WHITE, INK, 6, g)
    shape(poly([(-30, 38), (0, 38), (-40, 70)]), WHITE, INK, 5, g)
    shape(rect(-26, 30, 32, 12), WHITE, None, 0, g)
    text(txt, 0, 2, 46, FONT_TITLE, INK, parent=g)
    return g


def head_dot(parent, x, y, r, happy=True, col=WHITE):
    g = G(parent, x, y)
    shape(circle(0, 0, r), col, INK, 4, g)
    if happy:
        stroke(smooth([(-r * 0.4, r * 0.15), (0, r * 0.45), (r * 0.4, r * 0.15)], closed=False), INK, 4, g)
    else:
        stroke(line((-r * 0.35, r * 0.35), (r * 0.35, r * 0.35)), INK, 4, g)
    for sd in (-1, 1):
        shape(circle(sd * r * 0.32, -r * 0.15, r * 0.1), INK, None, 0, g)
    return g


def translator(parent=None, x=0, y=0, s=1.0):
    g = G(parent, x, y, s, name="translator")
    shape(rrect(-360, -220, 720, 440, 40), "#3a3f5c", INK, 10, g)
    shape(rrect(-320, -180, 640, 300, 20), "#0f2a1e", INK, 6, g)
    for k in range(9):
        stroke(line((-310, -170 + k * 34), (310, -170 + k * 34)), "#173d2c", 3, g)
    text("TRANSLATOR v9", -300, 170, 34, FONT_TITLE, "#8fe35a", align="LEFT", parent=g)
    for k, c in enumerate(("#ff4a5a", "#ffd84a", "#5bd36a")):
        shape(circle(200 + k * 50, 170, 16), c, INK, 4, g)
    return g


def dog(parent=None, x=0, y=0, s=1.0, col="#c98a4a", spot="#8a5a2a", flip=False):
    """simple side-view dog sniffing (origin = feet centre); returns (group, tail)"""
    g = G(parent, x, y, (-s if flip else s, s), name="dog")
    tail = G(g, -150, -170)
    stroke(smooth([(0, 0), (-40, -50), (-30, -100)], closed=False), INK, 26, tail)
    stroke(smooth([(0, 0), (-40, -50), (-30, -100)], closed=False), col, 14, tail)
    for xx in (-110, -60, 60, 110):
        tube([(xx, -110), (xx, 0)], col, 26, g, lw=7)
    shape(ellipse(0, -150, 170, 76), col, INK, 9, g)
    shape(blob(-40, -170, 40, seed=3, n=7, jit=0.2), spot, None, 0, g)
    shape(ellipse(150, -200, 70, 60), col, INK, 9, g)
    shape(ellipse(210, -186, 40, 28), mix(col, WHITE, 0.3), INK, 7, g)
    shape(circle(240, -190, 13), INK, None, 0, g)
    shape(circle(160, -214, 9), INK, None, 0, g)
    shape(smooth([(110, -240), (90, -180), (120, -150), (140, -220)]), spot, INK, 7, g)
    return g, tail


def register(parent=None, x=0, y=0, s=1.0):
    """checkout counter with a till (origin = floor centre)"""
    g = G(parent, x, y, s, name="till")
    shape(rect(-300, -260, 600, 260), "#3d8bfd", INK, 9, g)
    shape(rect(-300, -260, 600, 40), "#6aa8ff", INK, 7, g)
    shape(rrect(80, -420, 200, 160, 16), "#c9ced6", INK, 8, g)
    shape(rrect(100, -400, 160, 60, 8), "#0f2a1e", INK, 5, g)
    text("$3.99", 180, -370, 34, FONT_TITLE, "#8fe35a", parent=g)
    return g


def scroll_paper(parent=None, x=0, y=0, s=1.0, length=900):
    """unrolled report lying on the floor (origin = roll end held up)"""
    g = G(parent, x, y, s, name="scroll")
    shape(rect(0, -10, length, 40), "#fff8e8", INK, 6, g)
    for k in range(int(length / 46)):
        stroke(line((20 + k * 46, 0), (40 + k * 46, 0)), "#9aa3b5", 4, g)
        stroke(line((20 + k * 46, 14), (34 + k * 46, 14)), "#9aa3b5", 4, g)
    shape(ellipse(length, 10, 26, 34), "#fff1d0", INK, 6, g)
    return g


def card(parent=None, title="REASON 1", sub="", col=PAL["pink"], col2="#ff9fcd"):
    """chapter card: rich colour field, big bubble title, short subtitle"""
    g = G(parent, 0, 0, name="card")
    shape(rect(-300, -300, 2520, 1700), col, None, 0, g)
    for k in range(14):
        a0 = math.radians(k * 360 / 14)
        a1 = math.radians((k + 0.5) * 360 / 14)
        shape(poly([(960, 470), (960 + math.cos(a0) * 2400, 470 + math.sin(a0) * 2400),
                    (960 + math.cos(a1) * 2400, 470 + math.sin(a1) * 2400)]), col2, None, 0, g, alpha=0.5)
    t = G(g, 960, 430)
    text(title, 0, 0, 230, FONT_TITLE, WHITE, INK, 20, t)
    s_ = G(g, 960, 640)
    if sub:
        shape(rrect(-len(sub) * 22 - 50, -56, len(sub) * 44 + 100, 112, 56), INK, None, 0, s_)
        text(sub, 0, 2, 72, FONT_TITLE, "#ffe066", parent=s_)
    return g, t, s_


def brain(parent=None, x=0, y=0, s=1.0, mood="whisper"):
    """cute pink brain character (origin = centre)"""
    g = G(parent, x, y, s, name="brain")
    shape(blob(0, 0, 170, seed=5, n=11, jit=0.08), "#ff9fbe", INK, 9, g)
    shape(blob(-50, -50, 70, seed=6, n=8, jit=0.1), "#ffc6d8", None, 0, g)
    for (a, b, c) in (((-120, -40), (-60, -90), (0, -40)), ((0, -60), (60, -100), (110, -30)), ((-110, 50), (-40, 10), (20, 60)),
                      ((30, 40), (90, 0), (130, 50))):
        stroke(smooth([a, b, c], closed=False), "#e0708f", 7, g)
    for sd in (-1, 1):
        shape(circle(sd * 40, 30, 14), INK, None, 0, g)
        shape(circle(sd * 40 - 4, 25, 5), WHITE, None, 0, g)
    if mood == "whisper":
        shape(ellipse(0, 80, 14, 10), "#3a1020", None, 0, g)
    else:
        stroke(smooth([(-20, 74), (0, 88), (20, 74)], closed=False), INK, 6, g)
    return g


def storm(parent=None, x=0, y=0, s=1.0, rain=True):
    """small dark storm cloud (origin = centre)"""
    g = G(parent, x, y, s, name="storm")
    for (cx, cy, r) in ((-50, 10, 50), (0, -20, 64), (54, 6, 48)):
        shape(circle(cx, cy, r), "#5a6272", INK, 7, g)
    shape(rect(-90, 0, 180, 50), "#5a6272", None, 0, g)
    stroke(line((-96, 52), (96, 52)), INK, 7, g)
    shape(poly([(0, 40), (-24, 100), (0, 96), (-12, 140), (26, 80), (2, 84), (16, 40)]), PAL["yellow"], INK, 5, g)
    if rain:
        for k in (-60, -30, 40, 70):
            stroke(line((k, 66), (k - 8, 96)), "#7cc4f5", 7, g)
    return g


def earth(parent=None, x=960, y=540, s=1.0):
    g = G(parent, x, y, s, name="earth")
    shape(circle(0, 0, 300), "#3d8bfd", INK, 12, g)
    for pts in ([(-200, -120), (-120, -200), (-30, -160), (-60, -60), (-160, -20)], [(40, -40), (160, -120), (240, -20), (180, 100),
                                                                                       (80, 60)],
                [(-180, 80), (-80, 60), (-40, 160), (-120, 230)]):
        shape(smooth(pts), "#5bd36a", INK, 7, g)
    shape(circle(-120, -150, 40), WHITE, None, 0, g, alpha=0.35)
    for sd in (-1, 1):
        shape(ellipse(sd * 80, 0, 26, 34), INK, None, 0, g)
        shape(circle(sd * 80 - 8, -10, 9), WHITE, None, 0, g)
    shape(path("M-90,70 L90,70 A90,90 0 0 1 -90,70 Z"), "#3a1020", INK, 7, g)
    shape(rect(-70, 70, 140, 22), WHITE, None, 0, g)
    shape(path("M200,-170 q-24,44 0,60 q24,-16 0,-60 Z"), "#bfe8ff", INK, 5, g)
    return g


def polar_bear(parent=None, x=0, y=0, s=1.0):
    """cute white bear sitting (origin = ground centre)"""
    g = G(parent, x, y, s, name="bear")
    shape(ellipse(0, -150, 140, 150), WHITE, INK, 9, g)
    shape(ellipse(0, -120, 80, 90), "#eef4fa", None, 0, g)
    for sd in (-1, 1):
        shape(ellipse(sd * 90, -20, 60, 34), WHITE, INK, 8, g)
        shape(ellipse(sd * 110, -150, 34, 60, rot=sd * 20), WHITE, INK, 8, g)
    shape(circle(0, -340, 110), WHITE, INK, 9, g)
    for sd in (-1, 1):
        shape(circle(sd * 80, -420, 34), WHITE, INK, 8, g)
        shape(circle(sd * 80, -420, 16), "#ffc6d8", None, 0, g)
        shape(circle(sd * 40, -350, 11), INK, None, 0, g)
        shape(ellipse(sd * 70, -306, 20, 12), "#ffc6d8", None, 0, g, alpha=0.8)
    shape(ellipse(0, -300, 40, 30), "#eef4fa", INK, 6, g)
    shape(ellipse(0, -312, 16, 11), INK, None, 0, g)
    return g


def gauge(parent=None, x=0, y=0, s=1.0):
    """blood-pressure dial; returns (group, needle) - needle rot -60 (low) .. +60 (high)"""
    g = G(parent, x, y, s, name="gauge")
    shape(circle(0, 0, 170), WHITE, INK, 10, g)
    for k, c in enumerate(("#5bd36a", "#ffd84a", "#ff4a5a")):
        a0, a1 = -150 + k * 40, -150 + (k + 1) * 40
        pts = [(0, 0)] + [(math.cos(math.radians(a)) * 140, math.sin(math.radians(a)) * 140) for a in range(a0, a1 + 1, 5)]
        shape(poly(pts), c, None, 0, g)
    shape(circle(0, 0, 70), WHITE, None, 0, g)
    text("BP", 0, 90, 50, FONT_TITLE, INK, parent=g)
    ndl = G(g, 0, 0)
    shape(poly([(-10, 0), (0, -130), (10, 0)]), INK, None, 0, ndl)
    shape(circle(0, 0, 16), INK, None, 0, g)
    return g, ndl


def scanner(parent=None, x=960, y=700, s=1.0):
    """brain scanner ring with bed (origin = floor centre)"""
    g = G(parent, x, y, s, name="scanner")
    shape(rect(-420, -170, 840, 60), "#c9ced6", INK, 8, g)
    shape(rect(-80, -110, 160, 110), "#aab2bd", INK, 8, g)
    shape(circle(200, -300, 240), "#eef1f6", INK, 10, g)
    shape(circle(200, -300, 130), "#3a3f5c", INK, 8, g)
    shape(rect(330, -480, 50, 40), PAL["blue"], INK, 5, g)
    return g


def monitor(parent=None, x=0, y=0, s=1.0):
    """screen with a brain whose 'alarm' can switch red -> calm; returns (group, alarm, calm)"""
    g = G(parent, x, y, s, name="monitor")
    shape(rrect(-260, -200, 520, 380, 30), "#3a3f5c", INK, 9, g)
    shape(rrect(-230, -170, 460, 300, 16), "#0f1d33", INK, 6, g)
    shape(rect(-30, 180, 60, 60), "#3a3f5c", INK, 7, g)
    shape(blob(0, -20, 110, seed=5, n=11, jit=0.08), "#ff9fbe", INK, 6, g)
    alarm = G(g, 30, 10)
    shape(circle(0, 0, 44), "#ff3a3a", INK, 5, alarm)
    for k in range(8):
        a = math.radians(k * 45)
        stroke(line((math.cos(a) * 56, math.sin(a) * 56), (math.cos(a) * 82, math.sin(a) * 82)), "#ff3a3a", 8, alarm)
    calm = G(g, 30, 10)
    shape(circle(0, 0, 40), "#5bd36a", INK, 5, calm)
    stroke(smooth([(-16, 0), (-4, 12), (18, -14)], closed=False), WHITE, 7, calm)
    return g, alarm, calm


def clock(parent=None, x=0, y=0, s=1.0):
    """wall clock; returns (group, hand)"""
    g = G(parent, x, y, s, name="clock")
    shape(circle(0, 0, 120), WHITE, INK, 10, g)
    for k in range(12):
        a = math.radians(k * 30)
        stroke(line((math.cos(a) * 92, math.sin(a) * 92), (math.cos(a) * 106, math.sin(a) * 106)), INK, 6, g)
    hand_ = G(g, 0, 0)
    stroke(line((0, 0), (0, -84)), PAL["red"], 9, hand_)
    stroke(line((0, 0), (50, 0)), INK, 10, g)
    shape(circle(0, 0, 12), INK, None, 0, g)
    return g, hand_


def campfire_night(parent=None):
    """night scene for the tribe (full frame)"""
    g = G(parent, 0, 0, name="night")
    shape(rect(-300, -300, 2520, 1700), Grad([(0, "#1b1f4a"), (1, "#3a2a6a")], (0, 0), (0, 860)), None, 0, g)
    rnd = random.Random(3)
    for k in range(50):
        shape(circle(rnd.uniform(0, 1920), rnd.uniform(0, 600), rnd.uniform(2, 5)), WHITE, None, 0, g, alpha=0.8)
    shape(circle(1600, 160, 70), "#fff6c8", INK, 6, g)
    shape(rect(-300, 860, 2520, 400), "#3a2f4a", INK, 8, g)
    shape(circle(960, 820, 420), Grad([(0, "#ffb347", 0.5), (1, "#ffb347", 0.0)], (960, 820), radial=True, r=420), None, 0, g)
    return g
