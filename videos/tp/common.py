"""Shared helpers for the toilet-paper video shots."""
import json
import math
import os
import random
from doggo.core import *
from doggo import core as _core
from doggo.hosts import Caveman, tube, blob
from doggo.people import Person, hand_pos
from doggo.chars import Stickman
from doggo import ancient as A
from doggo import tpsets as S
from doggo import fx, ui

INK = "#111111"
WHITE = "#ffffff"
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORDS = json.load(open(os.path.join(_ROOT, "audio", "tp", "voice_master_words.json")))["words"]


def t0():
    return _core._state["t0"]


# ------------------------------------------------------------------ motion
def _base_scale(ob):
    return ob.scale.x, ob.scale.y


def pop(ob, t, d=0.22, k=0.55, ease="back"):
    """appear at shot-local t with an overshoot scale-in"""
    sx, sy = _base_scale(ob)
    show(ob, T(t))
    key(ob, T(t), sx=sx * k, sy=sy * k, ease=ease)
    key(ob, T(t + d), sx=sx, sy=sy, ease="ease")
    return ob


def pop_seq(obs, t, gap=0.25, **kw):
    for i, o in enumerate(obs):
        pop(o, t + i * gap, **kw)


def slide(ob, t, dx=0, dy=0, d=0.35, ease="out"):
    x, y = pos(ob)
    key(ob, T(t), x + dx, y + dy, ease=ease)
    key(ob, T(t + d), x, y)
    return ob


def move(ob, t_a, t_b, x, y, ease="ease"):
    bx, by = pos(ob)
    key(ob, T(t_a), bx, by, ease=ease)
    key(ob, T(t_b), x, y)


def spin(ob, t_a, t_b, deg, ease="lin"):
    key(ob, T(t_a), rot=0, ease=ease)
    key(ob, T(t_b), rot=deg)


def drift(z0=1.0, z1=1.05, cx=960, cy=540, d=4.0, cx1=None, cy1=None):
    cam(T(0), cx, cy, z0, ease="lin")
    cam(T(d), cx1 if cx1 is not None else cx, cy1 if cy1 is not None else cy, z1)


def punch(t, cx=960, cy=540, z0=1.0, z1=1.12, d=0.18):
    cam(T(t), cx, cy, z0, ease="out")
    cam(T(t + d), cx, cy, z1)


def jiggle(ob, t_a, t_b, amp=4, every=2, seed=3):
    wobble(ob, T(t_a), T(t_b), amp=amp, every=every, seed=seed)


def hop(ob, t, h=40, d=0.3):
    x, y = pos(ob)
    key(ob, T(t), x, y, ease="out")
    key(ob, T(t + d / 2), x, y - h, ease="in")
    key(ob, T(t + d), x, y)


# ------------------------------------------------------------------ speech
def talk(ch, a=0.0, b=99.0, open_="grin", closed="smile", alt=None):
    """flap ch's mouth on the narration's word timings within shot-local [a, b)"""
    st = t0()
    ws = [w for w in WORDS if st + a <= w["start"] < st + b]
    last_close = None
    for i, w in enumerate(ws):
        s = w["start"] - st
        e = w["end"] - st
        o = alt[i % len(alt)] if alt else open_
        ch.set(max(0.0, s), mouth=o)
        c = s + max(0.09, min(0.6 * (e - s), 0.22))
        ch.set(c, mouth=closed)
        last_close = c
    return last_close


def words_between(a, b):
    st = t0()
    return [w for w in WORDS if st + a <= w["start"] < st + b]


def wt(word, after=0.0):
    """shot-local start time of the first word matching `word` at/after shot-local `after`"""
    st = t0()
    wn = word.lower().strip(".,!?")
    for w in WORDS:
        if w["start"] >= st + after - 0.05 and w["word"].lower().strip(".,!?'\"") .startswith(wn):
            return w["start"] - st
    return after


# ------------------------------------------------------------------ cast
def grug(x=1450, y=1040, s=0.62, **kw):
    kw.setdefault("arms", "hip")
    return Caveman(None, x, y, s, **kw)


def grug_bust(x=1450, s=1.05, **kw):
    """waist-up Grug filling the right part of frame"""
    kw.setdefault("arms", "hip")
    return Caveman(None, x, 420 + 690 * s, s, **kw)


def you(x=600, y=1000, s=1.25, **kw):
    return Stickman(None, x, y, s, **kw)


def meter(rows, t, x=1500, y=560, s=0.85):
    g = S.meter_card(rows, None, x, y, s)
    pop(g, t)
    return g


def title_lines(lines, t=0.0, y=110, size=120, fills=None):
    g = group(None, 960, y)
    for i, ln in enumerate(lines):
        sz = size if i == 0 else size * 0.84
        fill = (fills[i] if fills else (WHITE if i == 0 else "#ffe066"))
        text(ln, 0, i * size * 0.86, sz, FONT_TITLE, fill, INK, sz * 0.085, g)
    if t is not None:
        pop(g, t)
    return g


def dim(alpha=0.35, col="#000000"):
    return shape(rect(-300, -300, 2520, 1700), col, None, 0, alpha=alpha)


def photo(key, x=960, y=500, w=900, crop=None, caption=None, t=0.0, rot=0):
    g = group(None, x, y, rot=rot)
    p = ui.photo(key, g, 0, 0, w, crop=crop, border=WHITE)
    if caption:
        hh = p.get("h", w * 0.66) if hasattr(p, "get") else w * 0.66
        S.label_tag(caption, 0, hh / 2 + 50, g, size=46)
    if t is not None:
        pop(g, t)
    return g


def vignette(alpha=0.35):
    return shape(rect(-300, -300, 2520, 1700), Grad([(0, "#000000", 0.0), (0.65, "#000000", 0.0), (1, "#000000", alpha)], (960, 540),
                                                    radial=True, r=1150), None, 0)
