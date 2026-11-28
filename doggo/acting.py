"""Character acting layer.

Wrap any Character (Stickman, Caveman, ...) in an Actor and direct it with shot-local seconds:
    a = Actor(Stickman, 600, 1000, 1.3, eyes="dot")
    a.pose(1.2, arms="up", mouth="open", lean=-8)    # anticipation -> action -> overshoot -> settle, squash & stretch
    a.jump(2.0, h=180)                                # crouch, launch stretch, hang, land squash
    a.move(3.0, 3.8, dx=600, legs=("run", "stand"))   # bouncing travel with a 2-pose leg cycle
    a.shiver(4.0, 5.0); a.nod(5.2); a.hit(6.0)
finish_actors() (called once per shot) adds automatic blinks.

Hierarchy: vis (show/hide, placement) -> g (acting transforms, pivot at the feet) -> character root (flip).
Object helpers at the bottom (pop_in, drop_in, toss, wiggle, path_keys) work on any group.
"""
import math
import random
from .core import *

ACTORS = []
BLINKABLE = {"dot", "wide", "worried", "angry", "side", "tiny", "half", "smug"}


def _clear():
    ACTORS.clear()


class Actor:
    def __init__(self, cls, x=960, y=1000, s=1.0, parent=None, flip=False, blink=True, **kw):
        self.vis = group(parent, x, y, name="actor")
        self.g = group(self.vis, 0, 0, name="act")
        self.ch = cls(self.g, 0, 0, s, flip=flip, **kw)
        self.s = s
        self.blink = blink
        self.cx = self.cy = self.crot = 0.0
        self.hrot = 0.0
        ACTORS.append(self)

    # ------------------------------------------------------------ basics
    @property
    def head(self):
        return getattr(self.ch, "head", None)

    def set(self, t, **slots):
        if slots:
            self.ch.set(t, **slots)
        return self

    def _k(self, t, x=None, y=None, rot=None, sx=None, sy=None, ease="ease"):
        key(self.g, T(t), x, y, rot=rot, sx=sx, sy=sy, ease=ease)

    def place(self, t, dx=None, dy=None, lean=None, ease="const"):
        """jump-cut the actor to an offset / lean at t (no in-between)"""
        self.cx = self.cx if dx is None else dx
        self.cy = self.cy if dy is None else dy
        self.crot = self.crot if lean is None else lean
        self._k(t, self.cx, self.cy, rot=self.crot, ease=ease)
        return self

    # ------------------------------------------------------------ acting
    def pose(self, t, lean=None, dx=None, dy=None, sq=0.08, ant=0.08, settle=0.2, **slots):
        """pose change with anticipation, stretch, overshoot and settle"""
        ta = max(0.0, t - ant)
        if sq:
            self._k(max(0.0, ta - 0.05), sx=1, sy=1)
            self._k(ta, sx=1 + sq * 0.7, sy=1 - sq * 0.7, ease="out")
            self._k(t, sx=1 - sq * 0.45, sy=1 + sq * 0.8, ease="out")
            self._k(t + 0.08, sx=1 + sq * 0.25, sy=1 - sq * 0.25)
            self._k(t + settle, sx=1, sy=1)
        if lean is not None or dx is not None or dy is not None:
            nx = self.cx if dx is None else dx
            ny = self.cy if dy is None else dy
            nr = self.crot if lean is None else lean
            self._k(ta, self.cx, self.cy, rot=self.crot, ease="out")
            ox, oy, orr = nx + (nx - self.cx) * 0.12, ny + (ny - self.cy) * 0.12, nr + (nr - self.crot) * 0.25
            self._k(t + 0.06, ox, oy, rot=orr)
            self._k(t + settle, nx, ny, rot=nr)
            self.cx, self.cy, self.crot = nx, ny, nr
        self.set(t, **slots)
        return self

    def hit(self, t, amt=0.28, d=0.22, **slots):
        """impact squash (getting bonked, landing, a door falling on you)"""
        self._k(max(0.0, t - 0.02), sx=1, sy=1)
        self._k(t, sx=1 + amt, sy=1 - amt, ease="out")
        self._k(t + d * 0.5, sx=1 - amt * 0.3, sy=1 + amt * 0.3)
        self._k(t + d, sx=1, sy=1)
        self.set(t, **slots)
        return self

    def jump(self, t, h=170, d=0.45, dx=0.0, dy=0.0, land_sq=0.22, air=None, land=None):
        """crouch -> launch -> hang -> land.  air/land: slot dicts applied at take-off / landing"""
        x0, y0 = self.cx, self.cy
        x1, y1 = x0 + dx, y0 + dy
        self._k(max(0.0, t - 0.12), sx=1, sy=1)
        self._k(t - 0.03, sx=1.16, sy=0.84, ease="out")
        self._k(t + 0.05, sx=0.86, sy=1.18)
        self._k(t + d * 0.5, sx=1, sy=1)
        self._k(t - 0.03, x0, y0, ease="out")
        self._k(t + d * 0.5, (x0 + x1) / 2, min(y0, y1) - h, ease="in")
        self._k(t + d, x1, y1, ease="out")
        self._k(t + d, sx=1 + land_sq, sy=1 - land_sq, ease="out")
        self._k(t + d + 0.08, sx=1 - land_sq * 0.3, sy=1 + land_sq * 0.3)
        self._k(t + d + 0.18, sx=1, sy=1)
        if air:
            self.set(t, **air)
        if land:
            self.set(t + d, **land)
        self.cx, self.cy = x1, y1
        return self

    def move(self, t_a, t_b, dx=0.0, dy=0.0, hop=14, step=0.14, legs=None, lean=None):
        """bouncing travel to a new offset; legs=('run','stand') alternates a 2-pose cycle"""
        x0, y0 = self.cx, self.cy
        x1, y1 = x0 + dx, y0 + dy
        n = max(1, int(round((t_b - t_a) / step)))
        if lean is not None:
            self._k(t_a, rot=self.crot, ease="out")
            self._k(t_a + 0.1, rot=lean)
        for i in range(n + 1):
            u = i / n
            t = t_a + (t_b - t_a) * u
            b = 0 if i in (0, n) else (-hop if i % 2 else 0)
            self._k(t, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + b, ease="lin")
            if legs and i < n:
                self.set(t, legs=legs[i % len(legs)])
        if lean is not None:
            self._k(t_b, rot=lean)
            self._k(t_b + 0.15, rot=self.crot)
        self.cx, self.cy = x1, y1
        return self

    def shiver(self, t_a, t_b, amp=4.0, every=2, rot=1.5, seed=5):
        rnd = random.Random(seed)
        f = T(t_a)
        while f < T(t_b):
            key(self.g, f, self.cx + rnd.uniform(-amp, amp), self.cy + rnd.uniform(-amp * 0.5, amp * 0.5),
                rot=self.crot + rnd.uniform(-rot, rot), ease="const")
            f += every
        key(self.g, T(t_b), self.cx, self.cy, rot=self.crot, ease="const")
        return self

    def spin(self, t_a, t_b, deg, ease="lin"):
        self._k(t_a, rot=self.crot, ease=ease)
        self.crot += deg
        self._k(t_b, rot=self.crot)
        return self

    def face(self, t, left):
        """turn to face screen-left (left=True) or screen-right at t (instant, like a pose swap)"""
        r = self.ch.root
        k = abs(r.scale.y)
        if not getattr(self, "_faced", False):
            key(r, T(0) - 1, sx=r.scale.x, sy=k, ease="const")
            self._faced = True
        key(r, T(t), sx=(-k if left else k), sy=k, ease="const")
        return self

    def scale(self, t, k, ease="ease"):
        self._k(t, sx=k, sy=k, ease=ease)
        return self

    def nod(self, t, deg=6.0, d=0.22):
        h = self.head
        if h is None:
            return self
        key(h, T(t), rot=self.hrot, ease="out")
        key(h, T(t + d * 0.4), rot=self.hrot + deg, ease="ease")
        key(h, T(t + d), rot=self.hrot)
        return self

    def tilt(self, t, deg, d=0.15):
        h = self.head
        if h is None:
            return self
        key(h, T(max(0.0, t - d)), rot=self.hrot, ease="out")
        key(h, T(t), rot=deg)
        self.hrot = deg
        return self

    def show(self, on=None, off=None):
        show(self.vis, T(on) if on is not None else None, T(off) if off is not None else None)
        return self


def finish_actors(span=14.0, seed=11):
    """automatic blinks for every Actor built in this shot"""
    rnd = random.Random(seed)
    for a in ACTORS:
        sw = getattr(a.ch, "sw", {}).get("eyes")
        if not a.blink or sw is None:
            continue
        a.ch.ensure("eyes", "closed")
        tl = sorted(sw.timeline)
        t = rnd.uniform(0.6, 1.6)
        while t < span:
            f = T(t)
            cur = sw.default
            for fr, nm in tl:
                if fr <= f:
                    cur = nm
            near = any(f - 3 <= fr <= f + 5 for fr, _ in tl)
            if cur in BLINKABLE and not near:
                sw.at(f, "closed")
                sw.at(f + 3, cur)
            t += rnd.uniform(2.0, 3.8)
    ACTORS.clear()


# ------------------------------------------------------------------ any-object helpers
def pop_in(ob, t, d=0.24, k=0.3, over=1.12):
    """appear at shot-local t: tiny -> overshoot -> rest (snappier than an eased back-out)"""
    sx, sy = ob.scale.x, ob.scale.y
    show(ob, T(t))
    key(ob, T(t), sx=sx * k, sy=sy * k, ease="out")
    key(ob, T(t + d * 0.55), sx=sx * over, sy=sy * over, ease="ease")
    key(ob, T(t + d), sx=sx, sy=sy)
    return ob


def drop_in(ob, t, h=500, d=0.2, sq=0.22, show_it=True):
    """fall in from above and land with a squash (pivot should be at the object's base)"""
    x, y = pos(ob)
    sx, sy = ob.scale.x, ob.scale.y
    if show_it:
        show(ob, T(t))
    key(ob, T(t), x, y - h, ease="in")
    key(ob, T(t + d), x, y)
    key(ob, T(t), sx=sx * 0.9, sy=sy * 1.1, ease="ease")
    key(ob, T(t + d), sx=sx * (1 + sq), sy=sy * (1 - sq), ease="out")
    key(ob, T(t + d + 0.08), sx=sx * (1 - sq * 0.3), sy=sy * (1 + sq * 0.3))
    key(ob, T(t + d + 0.18), sx=sx, sy=sy)
    return ob


def toss(ob, t, d, dx, dy, h=200, spin=0.0, every=2):
    """ballistic arc (keys every `every` frames) with optional spin (deg)"""
    x, y = pos(ob)
    r0 = -math.degrees(ob.rotation_euler.z)
    f0, f1 = T(t), T(t + d)
    n = max(1, (f1 - f0) // every)
    for i in range(n + 1):
        u = i / n
        key(ob, f0 + (f1 - f0) * u, x + dx * u, y + dy * u - 4 * h * u * (1 - u), rot=r0 + spin * u, ease="lin")
    return ob


def wiggle(ob, t_a, t_b, deg=6.0, every=3, seed=3):
    rnd = random.Random(seed)
    r0 = -math.degrees(ob.rotation_euler.z)
    f = T(t_a)
    sgn = 1
    while f < T(t_b):
        key(ob, f, rot=r0 + sgn * deg * rnd.uniform(0.6, 1.0), ease="const")
        sgn = -sgn
        f += every
    key(ob, T(t_b), rot=r0, ease="const")
    return ob


def path_keys(ob, t_a, t_b, pts, every=2, jitter=0.0, seed=4, ease="lin"):
    """move through a polyline of points (Catmull-Rom smoothed), keys every `every` frames"""
    rnd = random.Random(seed)
    P = list(pts)
    f0, f1 = T(t_a), T(t_b)
    n = max(1, (f1 - f0) // every)

    def cr(u):
        m = len(P) - 1
        s = min(u * m, m - 1e-6)
        i = int(s)
        tt = s - i
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[min(i + 1, m)], P[min(i + 2, m)]
        return tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * tt + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * tt * tt +
                            (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * tt ** 3) for k in (0, 1))
    for i in range(n + 1):
        x, y = cr(i / n)
        key(ob, f0 + (f1 - f0) * i / n, x + rnd.uniform(-jitter, jitter), y + rnd.uniform(-jitter, jitter), ease=ease)
    return ob


def grow(ob, t, d, k0, k1, ease="ease"):
    sx, sy = ob.scale.x, ob.scale.y
    key(ob, T(t), sx=sx * k0, sy=sy * k0, ease=ease)
    key(ob, T(t + d), sx=sx * k1, sy=sy * k1)
    return ob
