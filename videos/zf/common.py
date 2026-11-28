"""'Why humans say I'm fine' helpers: boiled (wobbly-line) cute Zorp + stickman, word timings from audio/zf."""
import json
import os
from videos.tp2.common import *
from doggo.zorp import Zorp, hand_at
from doggo.boil import Boiled, BOIL
from doggo.stick2 import Stick2
from doggo import glorp as GL
from doggo import zfprops as Z
from doggo import props2 as P

WORDS = json.load(open(os.path.join(ROOT, "audio", "zf", "voice_master_words.json")))["words"]
BOIL.update(n=3, jitter=1.6, every=3, span=12.0)
PINK, TEAL, YELLOW, VIOLET, ORANGE, BLUE = "#ff6fb1", "#2ec4b6", "#ffd84a", "#7c5cff", "#ff8a3d", "#3d8bfd"


def W(word, after=0.0):
    """absolute start time of the first word matching `word` at/after absolute `after` (for the cut list)"""
    wn = word.lower()
    for w in WORDS:
        if w["start"] >= after - 0.05 and w["word"].lower().strip(".,!?'\"").startswith(wn):
            return round(w["start"], 2)
    raise KeyError(word)


def wt(word, after=0.0):
    return W(word, t0() + after) - t0()


def talk(a, t_a=0.0, t_b=99.0, open_="grin", closed="smile", alt=None, nods=True):
    st = t0()
    ws = [w for w in WORDS if st + t_a <= w["start"] < st + t_b]
    for i, w in enumerate(ws):
        s, e = w["start"] - st, w["end"] - st
        a.set(max(0.0, s), mouth=alt[i % len(alt)] if alt else open_)
        a.set(s + max(0.09, min(0.6 * (e - s), 0.22)), mouth=closed)
        if nods and e - s > 0.34 and i % 2 == 0:
            a.nod(s, 4 if i % 4 == 0 else -4, 0.26)


def zorp(x=960, y=1010, s=0.8, **kw):
    for k, v in (("arms", "hip|hip"), ("mouth", "smile"), ("eyes", "dot"), ("brows", "soft")):
        kw.setdefault(k, v)
    return Actor(Boiled(Zorp), x, y, s, **kw)


def zbust(s=1.5, head_y=470, x=960, **kw):
    return zorp(x, head_y + 600 * s, s, **kw)


def guy(x=960, y=1010, s=1.4, **kw):
    kw.setdefault("arms", "down")
    kw.setdefault("mouth", "smile")
    return Actor(Boiled(Stick2), x, y, s, **kw)


def stage(col=WHITE, floor=True, band=None):
    S2.full(None, col)
    if band:
        shape(rect(-300, 0, 2520, 64), band, None, 0)
    if floor:
        shape(ellipse(960, 1015, 900, 40), "#000000", None, 0, alpha=0.05)


def zhand(a, pose, side=1):
    hx, hy = hand_at(pose, side)
    return hx * a.s, hy * a.s


def bubble(x, y, txt, t, w=None, h=140, tail=(-1, 1), size=64):
    w = w or max(300, len(txt) * size * 0.55 + 90)
    b = GL.bubble(None, x, y, txt, w, h, tail=tail, size=size)
    pop_in(b, t)
    return b


def twitch(a, t, n=8):
    a.ch.ensure("eyes", "twitch")
    f = T(t)
    for k in range(n):
        a.ch.sw["eyes"].at(f + 2 * k, "twitch" if k % 2 == 0 else "happy")
