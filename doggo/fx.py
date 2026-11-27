"""Effects: speed lines, explosion starburst, cavitation bubble, glows, impact rings, particles,
targeting brackets, motion swooshes, dizzy bubbles, sparkles."""
from .core import *
import random

INK = "#111111"


def glow(parent, x, y, r, color="#fff27a", a=0.8):
    return shape(circle(x, y, r), Grad([(0, color, a), (1, color, 0.0)], (x, y), radial=True, r=r), None, 0, parent)


def speed_lines(parent=None, cx=960, cy=540, n=34, r0=380, r1=1500, color="#ffffff", seed=1, w=(10, 26)):
    """radial manga speed lines (tapered wedges) around a centre"""
    rnd = random.Random(seed)
    g = group(parent)
    for i in range(n):
        a = math.radians(i * 360 / n + rnd.uniform(-5, 5))
        ri = r0 * rnd.uniform(0.8, 1.4)
        ww = rnd.uniform(*w)
        ca, sa = math.cos(a), math.sin(a)
        px, py = -sa, ca
        shape(poly([(cx + ca * ri, cy + sa * ri), (cx + ca * r1 + px * ww, cy + sa * r1 + py * ww),
                    (cx + ca * r1 - px * ww, cy + sa * r1 - py * ww)]), color, None, 0, g)
    return g


def speed_lines_anim(f0, f1, parent=None, every=2, **kw):
    """re-randomised speed lines flickering every few frames"""
    gs = []
    for k, f in enumerate(range(int(f0), int(f1), every)):
        g = speed_lines(parent, seed=k + 3, **kw)
        show(g, f, min(f + every, f1))
        gs.append(g)
    return gs


def starburst(parent=None, x=0, y=0, s=1.0, seed=2, core=True):
    """comic explosion: red outer spikes, orange, yellow, white core"""
    rnd = random.Random(seed)
    g = group(parent, x, y, s=s)
    for col, r0, r1, n in (("#e8141c", 120, 330, 15), ("#ff8a00", 100, 260, 14), ("#ffe014", 80, 190, 13)):
        pts = []
        for i in range(n * 2):
            a = math.radians(i * 180 / n + rnd.uniform(-6, 6))
            rr = (r1 * rnd.uniform(0.75, 1.1)) if i % 2 == 0 else r0 * rnd.uniform(0.8, 1.0)
            pts.append((math.cos(a) * rr, math.sin(a) * rr, "k"))
        shape(smooth(pts), col, None, 0, g)
    if core:
        shape(circle(0, 0, 110), Grad([(0, "#ffffff"), (0.45, "#ffffff"), (1, "#fff8a0", 0.0)], (0, 0), radial=True, r=110),
              None, 0, g)
    for i in range(12):
        a = rnd.uniform(0, 2 * math.pi)
        rr = rnd.uniform(300, 420)
        stroke(line((math.cos(a) * rr, math.sin(a) * rr), (math.cos(a) * (rr + 30), math.sin(a) * (rr + 30))), "#ffe014", 7, g)
    return g


def bubble(parent=None, x=0, y=0, r=150, seed=4):
    """the cavitation bubble: glowing yellow sphere with electric squiggles"""
    rnd = random.Random(seed)
    g = group(parent, x, y)
    glow(g, 0, 0, r * 1.35, "#fff36a", 0.6)
    shape(circle(0, 0, r), Grad([(0, "#fff95a"), (0.55, "#ffd21a"), (1, "#ffb000")], (r * -0.1, r * -0.1), radial=True, r=r),
          None, 0, g)
    for k in range(5):
        a = rnd.uniform(0, 2 * math.pi)
        pts = []
        for j in range(6):
            aa = a + j * 0.22
            rr = r * rnd.uniform(0.8, 1.12)
            pts.append((math.cos(aa) * rr, math.sin(aa) * rr, "k"))
        stroke(poly([p[:2] for p in pts], closed=False), "#f4ff6a", 5, g)
    return g


def particles(parent=None, cx=0, cy=0, n=20, spread=300, color="#ffc21a", r=(5, 9), seed=5):
    rnd = random.Random(seed)
    g = group(parent, cx, cy)
    for i in range(n):
        shape(circle(rnd.uniform(-spread, spread), rnd.uniform(-spread * 0.6, spread * 0.6), rnd.uniform(*r)), color, None, 0, g)
    return g


def impact_ring(parent=None, x=0, y=0, r=150, color="#ffffff", w=10):
    g = group(parent, x, y)
    for k in range(8):
        a0 = k * 45 + 8
        a1 = a0 + 28
        pts = [(math.cos(math.radians(a)) * r, math.sin(math.radians(a)) * r) for a in range(int(a0), int(a1) + 1, 7)]
        stroke(smooth(pts, closed=False), color, w, g)
    return g


def brackets(parent=None, x=960, y=540, w=480, h=300, color="#ffffff", lw=10, arm=70):
    """camera-viewfinder corner brackets centred at x,y"""
    g = group(parent, x, y)
    hw, hh = w / 2, h / 2
    for sx in (-1, 1):
        for sy in (-1, 1):
            stroke(poly([(sx * hw, sy * (hh - arm)), (sx * hw, sy * hh), (sx * (hw - arm), sy * hh)], closed=False), color, lw, g)
    return g


def target_box(parent=None, x=960, y=540, w=440, h=290, color="#3df21a", label="TARGET LOCKED", lw=8):
    """green lock-on frame with label in the top edge"""
    from .core import FONT_SANS
    g = group(parent, x, y)
    hw, hh = w / 2, h / 2
    gap = len(label) * 13 + 30
    stroke(poly([(-gap / 2 - 10, -hh), (-hw, -hh), (-hw, hh), (-hw + 70, hh)], closed=False), color, lw, g)
    stroke(poly([(gap / 2 + 10, -hh), (hw, -hh), (hw, hh), (hw - 70, hh)], closed=False), color, lw, g)
    text(label, 0, -hh, 30, FONT_SANS, color, parent=g)
    return g


def swoosh(parent=None, x=0, y=0, rx=600, ry=60, color="#ffffff", w=7, rot=0, gaps=True):
    """motion swirl ellipse around something (dodge/spin)"""
    g = group(parent, x, y, rot=rot)
    arcs = [(200, 330), (350, 520)] if gaps else [(0, 360)]
    for a0, a1 in arcs:
        pts = [(math.cos(math.radians(a)) * rx, math.sin(math.radians(a)) * ry) for a in range(a0, a1, 8)]
        stroke(smooth(pts, closed=False), color, w, g, taper=(0.3, 1))
    return g


def sparkle(parent=None, x=0, y=0, r=30, color="#ffe94a"):
    g = group(parent, x, y)
    shape(smooth([(0, -r, "k"), (r * 0.2, -r * 0.2), (r, 0, "k"), (r * 0.2, r * 0.2), (0, r, "k"), (-r * 0.2, r * 0.2),
                  (-r, 0, "k"), (-r * 0.2, -r * 0.2)]), color, INK, 3, g)
    return g


def bubbles_rising(parent=None, x=0, y=0, n=4, seed=7, r=(8, 16)):
    rnd = random.Random(seed)
    g = group(parent, x, y)
    for i in range(n):
        shape(circle(rnd.uniform(-30, 30), -i * 45, rnd.uniform(*r)), "#d8f0ff", "#9fd3f5", 3, g, alpha=0.8)
    return g


def gradient_cone(parent=None, x=0, y=0, length=600, half=230, color="#ff2a2a", rot=0):
    """attack-direction wedge: solid at the apex (x,y) fading out toward the far end (points LEFT)"""
    g = group(parent, x, y, rot=rot)
    shape(poly([(0, -40), (-length, -half), (-length, half), (0, 40)]),
          Grad([(0, color, 1.0), (0.65, color, 0.35), (1, color, 0.0)], (0, 0), (-length, 0)), None, 0, g)
    return g


def lightning(parent=None, x=0, y=0, pts=None, color="#7ff8ff", w=6):
    pts = pts or [(0, 0), (30, -40), (10, -60), (50, -100)]
    return stroke(poly(pts, closed=False), color, w, group(parent, x, y))


def water_puddle_cloud(parent=None, x=0, y=0, s=1.0, color="#c8a26a", alpha=0.85):
    g = group(parent, x, y, s=s)
    shape(smooth([(-120, 0), (-60, -30), (20, -20), (90, -36), (140, 0), (80, 28), (0, 20), (-80, 26)]), color, None, 0, g, alpha=alpha)
    return g
