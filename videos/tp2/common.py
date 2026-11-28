"""Shared helpers for the v2 toilet-paper video (pilot: first minute)."""
import json
import math
import os
import random
import functools
from doggo.core import *
from doggo import core as _core
from doggo.acting import Actor, finish_actors, pop_in, drop_in, toss, wiggle, path_keys, grow, _clear as _clear_actors
from doggo.stick2 import Stick2, hand
from doggo.hosts import Caveman, blob
from doggo.people import hand_pos
from doggo.sfx import sfx
from doggo import sets2 as S2
from doggo import ancient as A
from doggo import tpsets as S
from doggo import fx

_core.LWNORM[0] = (0.5, 0.7)          # outlines: thinner growth on close-ups, stay readable when small

INK = "#111111"
WHITE = "#ffffff"
_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORDS = json.load(open(os.path.join(_ROOT, "audio", "tp", "voice_master_words.json")))["words"]


def t0():
    return _core._state["t0"]


def shot(fn):
    @functools.wraps(fn)
    def run():
        _clear_actors()
        fn()
        finish_actors()
    return run


def wt(word, after=0.0):
    """shot-local start of the first word matching `word` at/after shot-local `after`"""
    st = t0()
    wn = word.lower().strip(".,!?")
    for w in WORDS:
        if w["start"] >= st + after - 0.05 and w["word"].lower().strip(".,!?'\"").startswith(wn):
            return w["start"] - st
    raise KeyError(f"word {word!r} not found after {after} (shot at {st})")


def talk(a, t_a=0.0, t_b=99.0, open_="grin", closed="smile", alt=None, nods=True):
    """lip-flap an Actor on the narration's word timings in shot-local [t_a, t_b); small head nods on long words"""
    st = t0()
    ws = [w for w in WORDS if st + t_a <= w["start"] < st + t_b]
    for i, w in enumerate(ws):
        s, e = w["start"] - st, w["end"] - st
        a.set(max(0.0, s), mouth=alt[i % len(alt)] if alt else open_)
        a.set(s + max(0.09, min(0.6 * (e - s), 0.22)), mouth=closed)
        if nods and e - s > 0.34 and i % 2 == 0:
            a.nod(s, 4 if i % 4 == 0 else -4, 0.26)


# ------------------------------------------------------------------ cast
def you(x=960, y=1000, s=1.3, parent=None, **kw):
    return Actor(Stick2, x, y, s, parent=parent, **kw)


def grug(x=1400, y=1000, s=0.62, parent=None, **kw):
    kw.setdefault("arms", "hip")
    return Actor(Caveman, x, y, s, parent=parent, **kw)


def frame(s=1.0, fx_=960, fy=540, parent=None):
    """group that shows design point (fx_, fy) at screen centre at scale s (build full-frame sets inside it)"""
    return group(parent, 960 - fx_ * s, 540 - fy * s, s=s)


def cam_punch(t, z1=1.08, d=0.12, cx=960, cy=540, z0=1.0, hold=None):
    """snap zoom on an impact (cut-in, no easing)"""
    cam(T(max(0.0, t)) - 1, cx, cy, z0, ease="const")
    cam(T(t), cx, cy, z1, ease="const")


def drift(d, z0=1.0, z1=1.04, cx=960, cy=540, cx1=None, cy1=None):
    cam(T(0), cx, cy, z0, ease="lin")
    cam(T(d), cx if cx1 is None else cx1, cy if cy1 is None else cy1, z1)


def shake_at(t, d=0.3, amp=14, cx=960, cy=540, zoom=1.0):
    shake(T(t), T(t + d), amp, cx, cy, zoom, every=2)


def vignette(alpha=0.28):
    return shape(rect(-300, -300, 2520, 1700), Grad([(0, "#000000", 0.0), (0.62, "#000000", 0.0), (1, "#000000", alpha)],
                                                    (960, 540), radial=True, r=1150), None, 0)


def speed_burst(t_a, t_b, cx=960, cy=540, color=WHITE, n=30, alpha=0.9, every=2):
    """animated radial speed lines (choppy redraw every `every` frames)"""
    fx.speed_lines_anim(T(t_a), T(t_b), None, every=every, cx=cx, cy=cy, n=n, color=color)


def puff(parent, x, y, t, n=5, r=46, spread=110, col="#f4f8fb", d=0.45, seed=2, up=40, alpha=0.95, **_):
    """soft dust / snow cloud: a main cloud that swells and fades + small puffs drifting out (no ink outline)"""
    rnd = random.Random(seed)
    m = group(parent, x, y)
    shape(blob(0, 0, r * 1.5, seed=seed, n=8, jit=0.22), col, None, 0, m, alpha=alpha)
    shape(blob(-r * 0.4, -r * 0.35, r * 0.8, seed=seed + 1, n=7, jit=0.15), mix(col, "#ffffff", 0.6), None, 0, m, alpha=alpha)
    show(m, T(t), T(t + d) + 1)
    key(m, T(t), x, y, s=0.45, ease="out")
    key(m, T(t + d * 0.5), x, y - up * 0.5, s=1.0, ease="ease")
    key(m, T(t + d), x, y - up, s=1.12)
    fade(m, T(t + d * 0.35), T(t + d), 1.0, 0.0)
    for i in range(n):
        a = math.radians(180 + 180 * i / max(1, n - 1) + rnd.uniform(-12, 12))
        g = group(parent, x, y)
        shape(blob(0, 0, r * rnd.uniform(0.45, 0.7), seed=seed + 10 + i, n=6, jit=0.2), col, None, 0, g, alpha=alpha)
        show(g, T(t), T(t + d) + 1)
        key(g, T(t), x, y, s=0.5, ease="out")
        key(g, T(t + d), x + math.cos(a) * spread, y + math.sin(a) * spread * 0.45 - up, s=1.0)
        fade(g, T(t + d * 0.4), T(t + d), 1.0, 0.0)


def impact_star(parent, x, y, t, s=1.0, d=0.18, col="#ffe066", col2="#ffffff"):
    """bright filled starburst on an impact (reference style), shown for a few frames"""
    g = group(parent, x, y, s=s)
    pts = []
    for k in range(20):
        a = 2 * math.pi * k / 20
        rr = 150 if k % 2 == 0 else 80
        pts.append((math.cos(a) * rr, math.sin(a) * rr))
    shape(poly(pts), col, "#ff8a1e", 8, g)
    shape(poly([(p[0] * 0.55, p[1] * 0.55) for p in pts]), col2, None, 0, g)
    show(g, T(t), T(t + d))
    return g


def motion_streaks(parent, x, y, t_a, t_b, length=260, n=4, dirx=1, col=INK):
    g = group(parent, x, y)
    for k in range(n):
        yy = (k - (n - 1) / 2) * 34
        stroke(line((0, yy), (-dirx * length * (0.6 + 0.4 * (k % 2)), yy)), col, 7, g)
    show(g, T(t_a), T(t_b))
    return g
