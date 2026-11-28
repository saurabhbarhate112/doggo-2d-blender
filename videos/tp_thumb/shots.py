"""YouTube thumbnails (designed on the 1920x1080 canvas, render with --scale 0.6667 for 1280x720)."""
import math
from doggo.core import *
from doggo.hosts import Caveman
from doggo.people import hand_pos
from doggo.chars import Stickman
from doggo import ancient as A
from doggo import tpsets as S
from doggo import fx

INK = "#111111"


def _bg(c1="#ffe066", c2="#ff7a1e"):
    shape(rect(-300, -300, 2520, 1700), Grad([(0, c1), (1, c2)], (1250, 450), radial=True, r=1300))
    fx.speed_lines(None, 1250, 450, 40, 500, 1600, "#ffffff", seed=5)


def _title(lines, x, y, size, fills):
    for i, (ln, f) in enumerate(zip(lines, fills)):
        text(ln, x, y + i * size * 0.95, size, FONT_TITLE, f, INK, size * 0.11, align="LEFT", rot=-3)


def t_sponge():
    _bg()
    A.holy_glow(None, 1180, 330, 300, "#ffffff", 16, 0.7)
    gr = Caveman(None, 1450, 1500, 1.25, arms="hip|sign", eyes="half", brows="smug", mouth="grin")
    hx, hy = hand_pos("sign", 1)
    A.tersorium(gr.root, hx + 30, hy + 110, 1.6, -22, wet=True)
    shape(circle(hx, hy, 34), "#f6c9a0", INK, 17, gr.root)
    st = Stickman(None, 330, 1180, 2.2, eyes="wide", mouth="scream", arms="face")
    for k in range(3):
        A.sweat(None, 470 + k * 40, 430 + k * 60, 2.2)
    _title(["BEFORE", "TOILET PAPER..."], 60, 120, 150, ["#ffffff", "#ffe066"])
    ar = group(None, 860, 560, rot=-25)
    stroke(line((-160, 0), (90, 0)), INK, 70, ar)
    stroke(line((-160, 0), (90, 0)), "#e8302a", 46, ar)
    shape(poly([(80, -70), (190, 0), (80, 70)]), "#e8302a", INK, 12, ar)


def t_goose():
    _bg("#bfe8ff", "#3a7fd9")
    gr = Caveman(None, 1420, 1560, 1.3, arms="hip|thumbs", eyes="happy", mouth="grin")
    A.goose(None, 860, 1080, 1.25, "angry", flip=False, honk=True)
    A.tp_roll(None, 330, 1010, 1.5, "empty")
    xg = S.xmark(None, 330, 810, 160)
    _title(["NO TOILET", "PAPER?!"], 60, 120, 160, ["#ffffff", "#ffe066"])


SHOTS = [(0, 1, t_sponge), (1, 2, t_goose)]
