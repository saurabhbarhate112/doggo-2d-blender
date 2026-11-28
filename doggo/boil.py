"""Line boil: a character drawn N times with different hand-drawn jitter; the copies take turns every few frames, so
outlines gently wobble like traditional hand-drawn animation.  Drop-in for an Actor's character class:
    Actor(Boiled(Stick2), x, y, s, ...)"""
from .core import *

BOIL = {"n": 3, "jitter": 1.8, "every": 3, "span": 40.0}


class _SwProxy:
    def __init__(self, owner, slot):
        self.owner, self.slot = owner, slot
        self.sws = [c.sw[slot] for c in owner.copies]

    @property
    def timeline(self):
        return self.sws[0].timeline

    @property
    def default(self):
        return self.sws[0].default

    @property
    def opts(self):
        return self.sws[0].opts

    def at(self, f, name):
        self.owner.ensure(self.slot, name)
        for sw in self.sws:
            sw.at(f, name)


class _Boiled:
    def __init__(self, cls, parent=None, x=0, y=0, s=1.0, flip=False, **kw):
        n, jit = BOIL["n"], BOIL["jitter"]
        self.jitter = jit
        self.root = group(parent, x, y, s=(-1 if flip else 1, 1), name="boil")
        self.copies, self.layers = [], []
        for i in range(n):
            gi = group(self.root)
            with styled(jitter=jit):
                self.copies.append(cls(gi, 0, 0, s, flip=False, **kw))
            self.layers.append(gi)
        sw = switch("0")
        for i, gi in enumerate(self.layers):
            sw.add(str(i), gi)
        f0 = T(0)
        k = 0
        for f in range(f0, f0 + int(BOIL["span"] * FPS), BOIL["every"]):
            sw.at(f, str(k % n))
            k += 1
        self.sw = {slot: _SwProxy(self, slot) for slot in self.copies[0].sw}

    def set(self, t, **kw):
        for c in self.copies:
            with styled(jitter=self.jitter):
                c.set(t, **kw)

    def ensure(self, slot, val):
        for c in self.copies:
            with styled(jitter=self.jitter):
                c.ensure(slot, val)

    @property
    def head(self):
        return [getattr(c, "head", None) for c in self.copies if getattr(c, "head", None) is not None]

    @property
    def arms(self):
        return [getattr(c, "arms", None) for c in self.copies]


def Boiled(cls):
    """class factory so Actor(Boiled(Stick2), ...) works; type name kept for Actor.size()"""
    def make(parent=None, x=0, y=0, s=1.0, flip=False, **kw):
        return _Boiled(cls, parent, x, y, s, flip, **kw)
    make.__name__ = cls.__name__
    return make
