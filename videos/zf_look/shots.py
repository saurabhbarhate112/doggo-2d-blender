"""Look test for the 'I'm fine' pilot: boiled (wobbly-line) Zorp + stickman, rich colours, clean white stage."""
from videos.tp3.common import *
from doggo.boil import Boiled, BOIL
from doggo.stick2 import Stick2


def bzorp(x, y, s, **kw):
    for k, v in (("arms", "hip|hip"), ("mouth", "smile"), ("ant", "up"), ("disguise", "full"), ("eyes", "dot")):
        kw.setdefault(k, v)
    return Actor(Boiled(Agent), x, y, s, kind="zorp", **kw)


def byou(x, y, s, **kw):
    return Actor(Boiled(Stick2), x, y, s, **kw)


@shot
def look():
    S2.full(None, WHITE)
    shape(ellipse(960, 1012, 900, 40), "#000000", None, 0, alpha=0.05)
    GL.house(None, 560, 1000, 1.25)
    fg, fa, fb = GL.flames(None, 560, 1000 - 470 * 1.25 + 60, 1.4)
    S2.flicker(fa, fb, T(0), T(5), 3)
    a = byou(640, 1010, 1.55, arms="down", eyes="dot", mouth="smile")
    a.pose(0.5, arms="thumbs", eyes="closed", mouth="grin", pop=10)
    b = GL.bubble(None, 450, 300, "I'M FINE :)", 470, 150, tail=(1, 1))
    pop_in(b, 0.6)
    f = T(1.6)
    for k in range(8):
        a.ch.sw["eyes"].at(f + k * 2, "squint" if k % 2 == 0 else "closed")
    a.set(1.6 + 16 / FPS, eyes="closed")
    z = bzorp(1450, 1010, 0.74, arms="hip|write", eyes="dot", mouth="smile")
    hx, hy = hand_pos("write", 1)
    GL.clipboard2(z.g, hx * 0.74 - 40, hy * 0.74 - 40, 0.8, -10)
    z.pose(1.2, eyes="half", brows="smug", mouth="smirk", pop=6)
    z.pose(2.4, eyes="wide", brows="raised", mouth="o", ant="zap", pop=12)
    z.pose(3.4, eyes="half", brows="worried", mouth="flat", ant="droop", pop=4)


@shot
def faces():
    S2.full(None, WHITE)
    ex = [("dot", "soft", "grin", "up"), ("half", "smug", "smirk", "up"), ("wide", "raised", "o", "zap"),
          ("half", "angry", "frown", "droop"), ("wide", "worried", "wobble", "droop"), ("happy", "raised", "laugh", "zap")]
    for i, (e, br, m, an) in enumerate(ex):
        Agent(None, 180 + i * 312, 1160, 0.62, kind="zorp", eyes=e, brows=br, mouth=m, ant=an, arms="hip|hip")


SHOTS = [(0, 4.5, look), (4.5, 5.5, faces)]
