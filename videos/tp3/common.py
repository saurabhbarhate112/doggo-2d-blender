"""Pilot 3 helpers: tp2 helpers + the alien host, with word timings from the pilot-3 voice."""
import json
import os
from videos.tp2.common import *
from doggo.aliens import Agent, mustache
from doggo import glorp as GL
from doggo import props2 as P

WORDS = json.load(open(os.path.join(ROOT, "audio", "tp3", "voice_master_words.json")))["words"]


def wt(word, after=0.0):
    st = t0()
    wn = word.lower().strip(".,!?")
    for w in WORDS:
        if w["start"] >= st + after - 0.05 and w["word"].lower().strip(".,!?'\"").startswith(wn):
            return w["start"] - st
    raise KeyError(f"word {word!r} not found after {after} (shot at {st})")


def talk(a, t_a=0.0, t_b=99.0, open_="grin", closed="smile", alt=None, nods=True):
    st = t0()
    ws = [w for w in WORDS if st + t_a <= w["start"] < st + t_b]
    for i, w in enumerate(ws):
        s, e = w["start"] - st, w["end"] - st
        a.set(max(0.0, s), mouth=alt[i % len(alt)] if alt else open_)
        a.set(s + max(0.09, min(0.6 * (e - s), 0.22)), mouth=closed)
        if nods and e - s > 0.34 and i % 2 == 0:
            a.nod(s, 4 if i % 4 == 0 else -4, 0.26)


def zorp(x=960, y=1010, s=0.72, parent=None, **kw):
    kw.setdefault("arms", "hip|hip")
    kw.setdefault("mouth", "smile")
    kw.setdefault("ant", "up")
    kw.setdefault("disguise", "full")
    return Actor(Agent, x, y, s, parent=parent, kind="zorp", **kw)


def zorp_bust(s=1.35, head_y=470, x=960, **kw):
    return zorp(x, head_y + 680 * s, s, **kw)
