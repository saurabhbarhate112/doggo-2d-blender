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

    # ------------------------------------------------------------ acting (pose-to-pose, no shape warping)
    def _hold(self, f):
        key(self.g, f, self.cx, self.cy, rot=self.crot, ease="const")

    def pose(self, t, lean=None, dx=None, dy=None, pop=7.0, antic=None, **kw):
        """pose swap at t with a 2-frame position pop (never stretches the drawing).
        antic: slots shown 3 frames earlier as an anticipation pose"""
        for k in ("sq", "settle"):
            kw.pop(k, None)
        if antic:
            self.set(max(0.0, t - 0.125), **antic)
        f = T(t)
        self._hold(f - 1)
        nx = self.cx if dx is None else dx
        ny = self.cy if dy is None else dy
        nr = self.crot if lean is None else lean
        key(self.g, f, nx + (nx - self.cx) * 0.15, ny - pop, rot=nr + (nr - self.crot) * 0.2, ease="const")
        self.cx, self.cy, self.crot = nx, ny, nr
        self._hold(f + 2)
        self.set(t, **kw)
        return self

    def hit(self, t, amt=16, d=None, **slots):
        """impact jolt: knocked down a few px, recovers in 4 frames"""
        if isinstance(amt, float) and amt < 1:
            amt = 16
        f = T(t)
        self._hold(f - 1)
        key(self.g, f, self.cx, self.cy + amt, rot=self.crot, ease="const")
        key(self.g, f + 2, self.cx, self.cy + amt * 0.4, rot=self.crot, ease="const")
        self._hold(f + 4)
        self.set(t, **slots)
        return self

    def jump(self, t, h=170, d=0.45, dx=0.0, dy=0.0, crouch=None, air=None, land=None, after=None, spin=0.0, every=2,
             land_t=0.13, **_):
        """crouch pose -> airborne on an arc (keyed on twos) -> landing pose -> after pose"""
        x0, y0, r0 = self.cx, self.cy, self.crot
        x1, y1 = x0 + dx, y0 + dy
        if crouch:
            self.set(max(0.0, t - 0.15), **crouch)
            key(self.g, T(max(0.0, t - 0.15)), x0, y0 + 10, rot=r0, ease="const")
        f0, f1 = T(t), T(t + d)
        n = max(1, (f1 - f0) // every)
        for i in range(n + 1):
            u = i / n
            key(self.g, f0 + (f1 - f0) * u, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u - 4 * h * u * (1 - u),
                rot=r0 + spin * u, ease="const")
        if air:
            self.set(t, **air)
        self.cx, self.cy, self.crot = x1, y1, r0 + spin
        if land:
            self.set(t + d, **land)
            key(self.g, f1, x1, y1 + 10, rot=self.crot, ease="const")
            self._hold(T(t + d + land_t))
        if after:
            self.set(t + d + land_t, **after)
        return self

    def move(self, t_a, t_b, dx=0.0, dy=0.0, hop=12, step=0.17, legs=None, lean=None, every=2):
        """travel on twos with a step bob; legs=('run','stand') alternates a leg cycle each step"""
        x0, y0 = self.cx, self.cy
        x1, y1 = x0 + dx, y0 + dy
        r = self.crot if lean is None else lean
        f0, f1 = T(t_a), T(t_b)
        n = max(1, (f1 - f0) // every)
        stepf = max(2, int(round(step * FPS)))
        for i in range(n + 1):
            f = f0 + (f1 - f0) * i // n
            u = i / n
            b = -hop if ((f - f0) // stepf) % 2 else 0
            key(self.g, f, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u + (b if i < n else 0), rot=r, ease="const")
        if legs:
            k = 0
            for f in range(f0, f1, stepf):
                self.ch.ensure("legs", legs[k % len(legs)])
                self.ch.sw["legs"].at(f, legs[k % len(legs)])
                k += 1
        self.cx, self.cy, self.crot = x1, y1, r
        return self

    def shiver(self, t_a, t_b, amp=2.0, every=2, rot=0.0, seed=5, lines=True):
        """cold / scared tremble: rhythmic 2 px shake on twos + blinking shake-lines beside the body"""
        f, k = T(t_a), 0
        while f < T(t_b):
            key(self.g, f, self.cx + (amp if k % 2 else -amp), self.cy, rot=self.crot, ease="const")
            f += every
            k += 1
        self._hold(T(t_b))
        if lines:
            shake_lines(self, t_a, t_b)
        return self

    def size(self):
        """(half width, body centre y, half height) in actor px"""
        base = self.ch.copies[0] if hasattr(self.ch, "copies") else self.ch
        if type(base).__name__ in ("Caveman", "Agent"):
            return 230 * self.s, -430 * self.s, 300 * self.s
        return 95 * self.s, -200 * self.s, 150 * self.s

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

    def _heads(self):
        h = self.head
        return [] if h is None else (list(h) if isinstance(h, (list, tuple)) else [h])

    def nod(self, t, deg=6.0, d=0.22):
        for h in self._heads():
            key(h, T(t), rot=self.hrot, ease="out")
            key(h, T(t + d * 0.4), rot=self.hrot + deg, ease="ease")
            key(h, T(t + d), rot=self.hrot)
        return self

    def tilt(self, t, deg, d=0.15):
        for h in self._heads():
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


def drop_in(ob, t, h=500, d=0.2, sq=0.0, show_it=True, bounce=14):
    """fall in from above (ease-in) and land with a small position bounce - no squash"""
    x, y = pos(ob)
    if show_it:
        show(ob, T(t))
    key(ob, T(t), x, y - h, ease="in")
    key(ob, T(t + d), x, y, ease="const")
    key(ob, T(t + d) + 2, x, y - bounce, ease="const")
    key(ob, T(t + d) + 4, x, y, ease="const")
    return ob


def shake_lines(a, t_a, t_b, every=3, col="#111111"):
    """cartoon tremble marks: short arcs either side of an actor, blinking"""
    hw, cy, hh = a.size()
    g1 = group(a.vis)
    g2 = group(a.vis)
    for g, ph in ((g1, 0), (g2, 1)):
        for sd in (-1, 1):
            for k in (-1, 1):
                x = sd * (hw + 26 + ph * 10)
                y = cy + k * hh * 0.45
                stroke(smooth([(x - sd * 8, y - 26), (x + sd * 6, y), (x - sd * 8, y + 26)], closed=False), col, 6, g)
    sw = switch("off")
    off = group(a.vis)
    sw.add("off", off)
    sw.add("a", g1)
    sw.add("b", g2)
    k = 0
    for f in range(T(t_a), T(t_b), every):
        sw.at(f, "a" if k % 2 == 0 else "b")
        k += 1
    sw.at(T(t_b), "off")
    return sw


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
