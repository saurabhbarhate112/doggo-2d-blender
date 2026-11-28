"""Style frames for the v2 look (bathroom + Stone Age snowscape), rendered as stills."""
from videos.tp2.common import *


@shot
def f_bath():
    S2.bathroom2(None)
    A.toilet(None, 900, 1000, 1.0)
    A.tp_holder(None, 1180, 560, 0.9, "empty")
    st = you(900, 770, 1.3, legs="sit", arms="reach", eyes="pin", mouth="o")
    gr = grug(1480, 1000, 0.62, arms="hip|wave", eyes="dot", mouth="grin")
    vignette(0.22)


@shot
def f_snow():
    S2.snowscape(None)
    g, fa, fb = S2.campfire(None, 380, 860, 0.8)
    gr = grug(1180, 1010, 0.66, arms="hip|wave", eyes="happy", mouth="grin")
    st = you(700, 1000, 1.25, costume=None, arms="hug2", eyes="pin", mouth="grit")
    vignette(0.2)


@shot
def f_close():
    S2.bathroom2(frame(2.2, 1180, 520))
    st = you(760, 1260, 3.0, arms="telescope", eyes="pin", mouth="o")


SHOTS = [(0, 1, f_bath), (1, 2, f_snow), (2, 3, f_close)]
