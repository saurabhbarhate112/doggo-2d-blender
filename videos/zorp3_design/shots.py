"""Cute Zorp (v3) design options + expression range."""
from videos.tp2.common import *
from doggo.zorp import Zorp


@shot
def options():
    S2.full(None, WHITE)
    for i, (arms, e, m, br) in enumerate((("hip|wave", "sparkle", "grin", "soft"), ("hip|thumbs", "dot", "smile", "raised"),
                                          ("present|hip", "happy", "laugh", "soft"))):
        x = 330 + i * 630
        shape(ellipse(x, 945, 210, 22), "#000000", None, 0, alpha=0.06)
        Zorp(None, x, 940, 0.8, eyes=e, mouth=m, arms=arms, brows=br)
    text("AGENT ZORP (final): hat + round glasses, no antennae", 960, 1015, 50, FONT_TITLE, "#3d8bfd", INK, 5)


@shot
def faces():
    S2.full(None, WHITE)
    ex = [("dot", "soft", "smile", "none"), ("sparkle", "raised", "grin", "none"), ("happy", "soft", "laugh", "none"),
          ("half", "smug", "smirk", "none"), ("wide", "raised", "o", "none"), ("shock", "worried", "shout", "none"),
          ("teary", "worried", "wobble", "none"), ("spiral", "none", "wobble", "none")]
    for i, (e, br, m, an) in enumerate(ex):
        Zorp(None, 240 + (i % 4) * 480, 520 + (i // 4) * 530, 0.5, eyes=e, brows=br, mouth=m, ant=an, outfit="both", arms="hip|hip")


SHOTS = [(0, 1, options), (1, 2, faces)]
