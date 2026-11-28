"""Undercover alien host: 4 design options on white (reference-2 look: clean white, soft floor shadow)."""
from videos.tp2.common import *
from doggo.aliens import Agent

NAMES = [("zorp", "AGENT ZORP", "two big eyes, joke-shop disguise"), ("blip", "AGENT BLIP", "one giant eye"),
         ("glorb", "AGENT GLORB", "three eyes, two lenses"), ("stack", "THE AGENTS", "three of them, one coat")]
POSES = {"zorp": dict(arms="hip|wave", eyes="dot", mouth="grin", ant="up"),
         "blip": dict(arms="present|hip", eyes="dot", mouth="smile", ant="up"),
         "glorb": dict(arms="thumbs|hip", eyes="dot", mouth="grin", ant="zap"),
         "stack": dict(arms="hip|point", eyes="dot", mouth="smirk", ant="up")}


@shot
def sheet():
    S2.full(None, WHITE)
    for i, (k, nm, sub) in enumerate(NAMES):
        x = 250 + i * 473
        shape(ellipse(x, 905, 190, 22), "#000000", None, 0, alpha=0.08)
        Agent(None, x, 900, 0.6, kind=k, disguise="full", **POSES[k])
        text(nm, x, 975, 58, FONT_TITLE, "#3d8bfd", INK, 5)
        text(sub, x, 1035, 34, FONT_HAND, "#555555")
    text("WHO SHOULD REPORT FROM EARTH?", 960, 70, 72, FONT_TITLE, "#ffe066", INK, 7)


@shot
def faces():
    S2.full(None, WHITE)
    exprs = [("dot", "grin", "up", "full"), ("wide", "o", "zap", "full"), ("half", "smirk", "up", "full"),
             ("shock", "shout", "zap", "glasses"), ("happy", "laugh", "up", "none"), ("dead", "wobble", "droop", "none")]
    for i, (e, m, a, d) in enumerate(exprs):
        x = 180 + i * 312
        Agent(None, x, 1120, 0.6, kind="zorp", eyes=e, mouth=m, ant=a, disguise=d, arms="hip|hip")
    text("AGENT ZORP: EXPRESSIONS (disguise on / slipping / off)", 960, 70, 58, FONT_TITLE, "#ffe066", INK, 6)


SHOTS = [(0, 1, sheet), (1, 2, faces)]
