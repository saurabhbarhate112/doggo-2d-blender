"""Cute Zorp (v3) design options + expression range."""
from videos.tp2.common import *
from doggo.zorp import Zorp


@shot
def options():
    S2.full(None, WHITE)
    rows = [("hat", "A  HAT + COAT", "hip|wave", "sparkle", "grin", "up"),
            ("both", "B  HAT + ROUND GLASSES", "hip|thumbs", "dot", "smile", "zap"),
            ("none", "C  NO HAT (antennae free)", "present|hip", "happy", "laugh", "heart")]
    for i, (o, nm, arms, e, m, a) in enumerate(rows):
        x = 330 + i * 630
        shape(ellipse(x, 945, 210, 22), "#000000", None, 0, alpha=0.06)
        Zorp(None, x, 940, 0.76, eyes=e, mouth=m, arms=arms, ant=a, outfit=o, brows="soft")
        text(nm, x, 1015, 50, FONT_TITLE, "#3d8bfd", INK, 5)


@shot
def faces():
    S2.full(None, WHITE)
    ex = [("dot", "soft", "smile", "up"), ("sparkle", "raised", "grin", "heart"), ("happy", "soft", "laugh", "zap"),
          ("half", "smug", "smirk", "up"), ("wide", "raised", "o", "zap"), ("shock", "worried", "shout", "droop"),
          ("teary", "worried", "wobble", "droop"), ("spiral", "none", "wobble", "droop")]
    for i, (e, br, m, an) in enumerate(ex):
        Zorp(None, 240 + (i % 4) * 480, 520 + (i // 4) * 530, 0.5, eyes=e, brows=br, mouth=m, ant=an, outfit="hat", arms="hip|hip")


SHOTS = [(0, 1, options), (1, 2, faces)]
