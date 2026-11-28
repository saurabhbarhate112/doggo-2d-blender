"""Core 2D engine for Blender.

Everything is authored in a 1920x1080 *pixel* space with y pointing DOWN (like SVG),
then mapped to Blender world units (1 px = 0.01 unit, y flipped).  Draw order is the
creation order (painter's algorithm): every new object is placed slightly higher in Z.

Public building blocks
    new_scene(bg)                       wipe + set up render/camera
    group(parent, x, y, rot, s)         transform node (Empty)
    shape(geom, fill, stroke, w, ...)   filled and/or outlined vector shape
    text(...), image(...)               typography and photos
    key(...), show(...), fade(...)      animation helpers
    cam(...)                            camera keys (pan / zoom / shake)
Geometry helpers: path("svg d"), smooth(points), poly(points), circle, ellipse, rrect, rect
"""
import bpy, math, re, os, random
from mathutils import Vector

PX = 0.01
W, H = 1920, 1080
FPS_NUM, FPS_DEN = 24000, 1001
FPS = FPS_NUM / FPS_DEN
EPS = 1e-3
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")
PHOTOS = os.path.join(ROOT, "assets", "photos")

_state = {"z": 0, "n": 0, "mats": {}, "fonts": {}, "imgs": {}, "t0": 0}


# ---------------------------------------------------------------- time
def F(t):
    """seconds (absolute timeline) -> frame number"""
    return int(round(t * FPS))


def set_shot_start(t0):
    _state["t0"] = t0


def T(t):
    """shot-local seconds -> absolute frame"""
    return F(_state["t0"] + t)


# ---------------------------------------------------------------- color
def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def rgba(c, a=None):
    """'#rrggbb' | '#rrggbbaa' | (r,g,b[,a]) 0..1 sRGB  ->  linear RGBA tuple"""
    if isinstance(c, str):
        h = c.lstrip("#")
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        al = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    else:
        r, g, b = c[:3]
        al = c[3] if len(c) > 3 else 1.0
    if a is not None:
        al = a
    return (_lin(r), _lin(g), _lin(b), al)


def mix(c1, c2, t):
    a, b = rgba(c1), rgba(c2)
    inv = lambda v: 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
    return tuple(inv(a[i] + (b[i] - a[i]) * t) for i in range(3))


class Grad:
    """Linear (p1->p2) or radial (center p1, radius r) gradient in the shape's local px space.
    stops: list of (pos 0..1, color[, alpha])"""

    def __init__(self, stops, p1=(0, 0), p2=(0, 100), radial=False, r=100):
        self.stops, self.p1, self.p2, self.radial, self.r = stops, p1, p2, radial, r

    def key(self):
        return ("G", tuple((s[0], str(s[1]), s[2] if len(s) > 2 else 1) for s in self.stops),
                self.p1, self.p2, self.radial, self.r)


# ---------------------------------------------------------------- scene
def new_scene(bg="#ffffff", res=(1920, 1080), samples=16):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _state.update(z=0, n=0, mats={}, fonts={}, imgs={}, layers=None)
    _COLL[0] = None
    _CLIP[0] = None
    _MONO[0] = None
    _SWITCHES.clear()
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = samples
    sc.cycles.use_denoising = False
    sc.cycles.use_adaptive_sampling = False
    sc.cycles.max_bounces = 0
    sc.cycles.transparent_max_bounces = 128
    sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
    sc.cycles.filter_width = 1.2
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.fps, sc.render.fps_base = 24, 1.001
    sc.render.film_transparent = False
    sc.view_settings.view_transform = "Standard"
    sc.view_settings.look = "None"
    sc.render.image_settings.file_format = "PNG"
    sc.render.image_settings.color_mode = "RGB"
    world = bpy.data.worlds.new("W")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = rgba(bg)
    world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    sc.world = world
    cd = bpy.data.cameras.new("cam")
    cd.type = "ORTHO"
    cd.ortho_scale = W * PX
    cd.clip_start, cd.clip_end = 0.1, 500
    co = bpy.data.objects.new("cam", cd)
    sc.collection.objects.link(co)
    co.location = (W / 2 * PX, -H / 2 * PX, 100)
    sc.camera = co
    return sc


_COLL = [None]


def _link(ob, parent):
    (_COLL[0] or bpy.context.scene.collection).objects.link(ob)
    if parent is not None:
        ob.parent = parent


def _world_z(ob):
    z = 0.0
    while ob is not None:
        z += ob.location.z
        ob = ob.parent
    return z


def _next_z():
    _state["z"] += 1
    return _state["z"] * EPS


def _place(ob, parent, x, y, z=None):
    """position in parent-local px; z from the painter counter (absolute)"""
    wz = _next_z() if z is None else z
    pz = _world_z(parent) if parent is not None else 0.0
    ob.location = (x * PX, -y * PX, wz - pz)


def _name(prefix):
    _state["n"] += 1
    return f"{prefix}{_state['n']}"


def group(parent=None, x=0, y=0, rot=0, s=1, name=None):
    ob = bpy.data.objects.new(name or _name("g"), None)
    ob.empty_display_size = 0.2
    _link(ob, parent)
    _place(ob, parent, x, y)
    ob.rotation_euler.z = -math.radians(rot)
    sx, sy = (s, s) if not isinstance(s, (tuple, list)) else s
    ob.scale = (sx, sy, 1)
    return ob


def bump(n=1):
    """reserve some z room (e.g. before building something meant to sit on top)"""
    _state["z"] += n


class layer:
    """with layer('fg'): objects go into a separate collection rendered as its own view layer.
    Use blur_below(px) once to blur everything that is NOT in the 'fg' layer (compositor)."""

    def __init__(self, name="fg"):
        self.name = name

    def __enter__(self):
        sc = bpy.context.scene
        c = bpy.data.collections.get(self.name)
        if c is None:
            c = bpy.data.collections.new(self.name)
            sc.collection.children.link(c)
        self.prev = _COLL[0]; _COLL[0] = c

    def __exit__(self, *a):
        _COLL[0] = self.prev


def blur_below(px=12, fg="fg"):
    """blur the base layer by px (1080p pixels); objects inside `with layer(fg)` stay sharp on top."""
    sc = bpy.context.scene
    c = bpy.data.collections.get(fg)
    if c is None:
        c = bpy.data.collections.new(fg)
        sc.collection.children.link(c)
    base = sc.view_layers[0]
    base.name = "base"
    base.layer_collection.children[fg].exclude = True
    vl = sc.view_layers.get("fglayer") or sc.view_layers.new("fglayer")
    for ch in vl.layer_collection.children:
        ch.exclude = ch.name != fg
    # hide scene-root objects from the fg layer: move them is not possible, so use holdout-free trick:
    # the base objects live in the scene master collection which every view layer renders, so we
    # instead put base objects in their own collection at build end (see finalize_layers()).
    sc.render.film_transparent = True
    sc.use_nodes = True
    nt = sc.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    rl1 = nt.nodes.new("CompositorNodeRLayers"); rl1.layer = "base"
    rl2 = nt.nodes.new("CompositorNodeRLayers"); rl2.layer = "fglayer"
    bl = nt.nodes.new("CompositorNodeBlur"); bl.filter_type = "GAUSS"
    bl.use_relative = True
    bl.factor_x = bl.factor_y = px / 1080 * 100 * (1080 / 1920)
    bl.factor_y = px / 1080 * 100
    bl.aspect_correction = "NONE"
    ao = nt.nodes.new("CompositorNodeAlphaOver")
    comp = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl1.outputs["Image"], bl.inputs["Image"])
    nt.links.new(bl.outputs["Image"], ao.inputs[1])
    nt.links.new(rl2.outputs["Image"], ao.inputs[2])
    nt.links.new(ao.outputs["Image"], comp.inputs["Image"])
    _state["layers"] = fg


def finalize_layers():
    """move objects linked to the scene master collection into a 'base' collection so the fg view layer
    can exclude them"""
    fg = _state.get("layers")
    if not fg:
        return
    sc = bpy.context.scene
    basec = bpy.data.collections.new("basecoll")
    sc.collection.children.link(basec)
    for ob in list(sc.collection.objects):
        if ob.type == "CAMERA":
            continue
        basec.objects.link(ob)
        sc.collection.objects.unlink(ob)
    for vl in sc.view_layers:
        for ch in vl.layer_collection.children:
            if vl.name == "base":
                ch.exclude = ch.name == fg
            else:
                ch.exclude = ch.name != fg


# ---------------------------------------------------------------- geometry
# A geometry is a list of subpaths; a subpath is (knots, closed) and
# a knot is (co, handle_left, handle_right) in local px coords (y down).

def _seg_to_knots(segs, closed):
    """segs: list of cubic segments (p0,c1,c2,p3)"""
    if not segs:
        return ([], closed)
    knots = []
    for i, (p0, c1, c2, p3) in enumerate(segs):
        hl = segs[i - 1][2] if i > 0 else (segs[-1][2] if closed else p0)
        knots.append([p0, hl, c1])
    if closed:
        # last point coincides with the first
        last = segs[-1][3]
        if math.dist(last, segs[0][0]) > 1e-6:
            # add a straight closing segment
            p0 = last
            knots.append([p0, segs[-1][2], p0])
            knots[0][1] = segs[0][0]
    else:
        knots.append([segs[-1][3], segs[-1][2], segs[-1][3]])
    return ([tuple(map(tuple, k)) for k in knots], closed)


def _line(a, b):
    return (a, (a[0] + (b[0] - a[0]) / 3, a[1] + (b[1] - a[1]) / 3),
            (a[0] + 2 * (b[0] - a[0]) / 3, a[1] + 2 * (b[1] - a[1]) / 3), b)


def _arc_to_cubic(p0, rx, ry, phi, fa, fs, p1):
    if rx == 0 or ry == 0:
        return [_line(p0, p1)]
    phi = math.radians(phi)
    cp, sp = math.cos(phi), math.sin(phi)
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    x1 = cp * dx + sp * dy
    y1 = -sp * dx + cp * dy
    rx, ry = abs(rx), abs(ry)
    lam = x1 * x1 / (rx * rx) + y1 * y1 / (ry * ry)
    if lam > 1:
        rx *= math.sqrt(lam); ry *= math.sqrt(lam)
    num = rx * rx * ry * ry - rx * rx * y1 * y1 - ry * ry * x1 * x1
    den = rx * rx * y1 * y1 + ry * ry * x1 * x1
    co = math.sqrt(max(0, num / den)) if den else 0
    if fa == fs:
        co = -co
    cx1, cy1 = co * rx * y1 / ry, -co * ry * x1 / rx
    cx = cp * cx1 - sp * cy1 + (p0[0] + p1[0]) / 2
    cy = sp * cx1 + cp * cy1 + (p0[1] + p1[1]) / 2
    ang = lambda ux, uy, vx, vy: math.atan2(ux * vy - uy * vx, ux * vx + uy * vy)
    t1 = ang(1, 0, (x1 - cx1) / rx, (y1 - cy1) / ry)
    dt = ang((x1 - cx1) / rx, (y1 - cy1) / ry, (-x1 - cx1) / rx, (-y1 - cy1) / ry)
    if not fs and dt > 0:
        dt -= 2 * math.pi
    elif fs and dt < 0:
        dt += 2 * math.pi
    n = max(1, int(math.ceil(abs(dt) / (math.pi / 2))))
    d = dt / n
    k = 4 / 3 * math.tan(d / 4)
    segs = []
    pt = lambda t: (cx + rx * math.cos(t) * cp - ry * math.sin(t) * sp, cy + rx * math.cos(t) * sp + ry * math.sin(t) * cp)
    der = lambda t: (-rx * math.sin(t) * cp - ry * math.cos(t) * sp, -rx * math.sin(t) * sp + ry * math.cos(t) * cp)
    t = t1
    for _ in range(n):
        a, b = pt(t), pt(t + d)
        da, db = der(t), der(t + d)
        segs.append((a, (a[0] + k * da[0], a[1] + k * da[1]), (b[0] - k * db[0], b[1] - k * db[1]), b))
        t += d
    segs[0] = (p0,) + segs[0][1:]
    segs[-1] = segs[-1][:3] + (p1,)
    return segs


_TOK = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")


def path(d, dx=0, dy=0, sc=1.0):
    """Parse an SVG path 'd' string into geometry (optionally offset/scaled)."""
    toks = _TOK.findall(d)
    i, cmd = 0, None
    cur = (0.0, 0.0); start = cur; prev_c = None; prev_q = None
    subs, segs = [], []

    def num():
        nonlocal i
        v = float(toks[i]); i += 1
        return v

    def flush(closed):
        nonlocal segs
        if segs:
            subs.append(_seg_to_knots(segs, closed))
        segs = []

    while i < len(toks):
        if re.match(r"[A-Za-z]", toks[i]):
            cmd = toks[i]; i += 1
            if cmd in "Zz":
                if math.dist(cur, start) > 1e-6:
                    segs.append(_line(cur, start))
                flush(True); cur = start; prev_c = prev_q = None
                continue
        rel = cmd.islower(); c = cmd.upper()
        ox, oy = cur if rel else (0, 0)
        if c == "M":
            flush(False)
            cur = (ox + num(), oy + num()); start = cur
            cmd = "l" if rel else "L"; prev_c = prev_q = None
        elif c == "L":
            p = (ox + num(), oy + num()); segs.append(_line(cur, p)); cur = p; prev_c = prev_q = None
        elif c == "H":
            p = ((cur[0] if rel else 0) + num(), cur[1]); segs.append(_line(cur, p)); cur = p; prev_c = prev_q = None
        elif c == "V":
            p = (cur[0], (cur[1] if rel else 0) + num()); segs.append(_line(cur, p)); cur = p; prev_c = prev_q = None
        elif c == "C":
            c1 = (ox + num(), oy + num()); c2 = (ox + num(), oy + num()); p = (ox + num(), oy + num())
            segs.append((cur, c1, c2, p)); prev_c = c2; prev_q = None; cur = p
        elif c == "S":
            c1 = (2 * cur[0] - prev_c[0], 2 * cur[1] - prev_c[1]) if prev_c else cur
            c2 = (ox + num(), oy + num()); p = (ox + num(), oy + num())
            segs.append((cur, c1, c2, p)); prev_c = c2; prev_q = None; cur = p
        elif c in "QT":
            if c == "Q":
                q = (ox + num(), oy + num())
            else:
                q = (2 * cur[0] - prev_q[0], 2 * cur[1] - prev_q[1]) if prev_q else cur
            p = (ox + num(), oy + num())
            c1 = (cur[0] + 2 / 3 * (q[0] - cur[0]), cur[1] + 2 / 3 * (q[1] - cur[1]))
            c2 = (p[0] + 2 / 3 * (q[0] - p[0]), p[1] + 2 / 3 * (q[1] - p[1]))
            segs.append((cur, c1, c2, p)); prev_q = q; prev_c = None; cur = p
        elif c == "A":
            rx, ry, phi, fa, fs = num(), num(), num(), num(), num()
            p = (ox + num(), oy + num())
            segs.extend(_arc_to_cubic(cur, rx, ry, phi, int(fa), int(fs), p)); cur = p; prev_c = prev_q = None
    flush(False)
    if dx or dy or sc != 1:
        subs = xform(subs, dx, dy, sc)
    return subs


def xform(geom, dx=0, dy=0, s=1.0, rot=0.0, sx=None, sy=None):
    """transform geometry: scale (s or sx/sy), rotate (deg, clockwise), then translate"""
    sx = s if sx is None else sx
    sy = s if sy is None else sy
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))

    def f(p):
        x, y = p[0] * sx, p[1] * sy
        return (x * cr - y * sr + dx, x * sr + y * cr + dy)
    out = []
    for knots, closed in geom:
        ks = [tuple(f(p) for p in k) for k in knots]
        if (sx < 0) != (sy < 0):
            pass
        out.append((ks, closed))
    return out


def smooth(pts, closed=True, t=1.0):
    """Catmull-Rom spline through points -> geometry.
    A point (x, y, 'k') is a sharp corner."""
    P = [(p[0], p[1]) for p in pts]
    corner = [len(p) > 2 and p[2] == "k" for p in pts]
    n = len(P)
    knots = []
    for i in range(n):
        p = P[i]
        if closed:
            a, b = P[(i - 1) % n], P[(i + 1) % n]
        else:
            a = P[i - 1] if i > 0 else p
            b = P[i + 1] if i < n - 1 else p
        if corner[i] or (not closed and (i == 0 or i == n - 1)):
            # corner: handles point 1/3 toward neighbours
            hl = (p[0] + (a[0] - p[0]) / 3, p[1] + (a[1] - p[1]) / 3) if (closed or i > 0) else p
            hr = (p[0] + (b[0] - p[0]) / 3, p[1] + (b[1] - p[1]) / 3) if (closed or i < n - 1) else p
            if not closed and i == 0:
                hr = (p[0] + (b[0] - p[0]) / 3, p[1] + (b[1] - p[1]) / 3)
            if not closed and i == n - 1:
                hl = (p[0] + (a[0] - p[0]) / 3, p[1] + (a[1] - p[1]) / 3)
        else:
            tx, ty = (b[0] - a[0]) / 6 * t, (b[1] - a[1]) / 6 * t
            hl, hr = (p[0] - tx, p[1] - ty), (p[0] + tx, p[1] + ty)
        knots.append((p, hl, hr))
    return [(knots, closed)]


def poly(pts, closed=True):
    return smooth([(p[0], p[1], "k") for p in pts], closed)


def line(*pts):
    return poly(pts, closed=False)


def ellipse(cx, cy, rx, ry, rot=0):
    k = 0.5522847498
    knots = []
    for ang in (0, 90, 180, 270):
        a = math.radians(ang)
        ca, sa = math.cos(a), math.sin(a)
        p = (rx * ca, ry * sa)
        tan = (-rx * sa * k, ry * ca * k)
        knots.append((p, (p[0] - tan[0], p[1] - tan[1]), (p[0] + tan[0], p[1] + tan[1])))
    return xform([(knots, True)], cx, cy, 1, rot)


def circle(cx, cy, r):
    return ellipse(cx, cy, r, r)


def rrect(x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    if r <= 0:
        return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])
    return path(f"M{x + r},{y} H{x + w - r} A{r},{r} 0 0 1 {x + w},{y + r} V{y + h - r} "
                f"A{r},{r} 0 0 1 {x + w - r},{y + h} H{x + r} A{r},{r} 0 0 1 {x},{y + h - r} "
                f"V{y + r} A{r},{r} 0 0 1 {x + r},{y} Z")


def rect(x, y, w, h):
    return poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)])


def geo_points(geom, n=8):
    """sample a geometry to a polyline (list of points) - handy for placing details"""
    out = []
    for knots, closed in geom:
        m = len(knots)
        rng = range(m if closed else m - 1)
        for i in rng:
            p0, _, c1 = knots[i]
            p3, c2, _ = knots[(i + 1) % m]
            for j in range(n):
                t = j / n
                u = 1 - t
                out.append((u ** 3 * p0[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * p3[0],
                            u ** 3 * p0[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * p3[1]))
        if not closed:
            out.append(knots[-1][0])
    return out


# ---------------------------------------------------------------- materials
def material(fill, alpha=1.0, clip=None):
    key = (fill.key() if isinstance(fill, Grad) else str(fill), round(alpha, 4), clip)
    m = _state["mats"].get(key)
    if m:
        return m
    m = bpy.data.materials.new(_name("m"))
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs[1].default_value = 1.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    mul = nt.nodes.new("ShaderNodeMath"); mul.operation = "MULTIPLY"
    nt.links.new(oi.outputs["Alpha"], mul.inputs[0])
    if isinstance(fill, Grad):
        tc = nt.nodes.new("ShaderNodeTexCoord")
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        cr = ramp.color_ramp
        stops = sorted(fill.stops, key=lambda s: s[0])
        while len(cr.elements) < len(stops):
            cr.elements.new(0.5)
        for el, s in zip(cr.elements, stops):
            el.position = s[0]
            el.color = rgba(s[1], s[2] if len(s) > 2 else None)
        p1 = Vector((fill.p1[0] * PX, -fill.p1[1] * PX, 0))
        sub = nt.nodes.new("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"
        nt.links.new(tc.outputs["Object"], sub.inputs[0]); sub.inputs[1].default_value = p1
        if fill.radial:
            ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"
            nt.links.new(sub.outputs[0], ln.inputs[0])
            dv = nt.nodes.new("ShaderNodeMath"); dv.operation = "DIVIDE"
            nt.links.new(ln.outputs["Value"], dv.inputs[0]); dv.inputs[1].default_value = fill.r * PX
        else:
            p2 = Vector((fill.p2[0] * PX, -fill.p2[1] * PX, 0))
            d = p2 - p1
            dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"
            nt.links.new(sub.outputs[0], dot.inputs[0]); dot.inputs[1].default_value = d / max(d.length_squared, 1e-9)
            dv = dot
        nt.links.new(dv.outputs["Value"], ramp.inputs[0])
        nt.links.new(ramp.outputs["Color"], em.inputs[0])
        am = nt.nodes.new("ShaderNodeMath"); am.operation = "MULTIPLY"
        nt.links.new(ramp.outputs["Alpha"], am.inputs[0]); am.inputs[1].default_value = alpha
        nt.links.new(am.outputs[0], mul.inputs[1])
    else:
        c = rgba(fill)
        em.inputs[0].default_value = (c[0], c[1], c[2], 1)
        mul.inputs[1].default_value = alpha * c[3]
    a_out = mul.outputs[0]
    if clip:
        a_out = _clip_nodes(nt, clip, a_out)
    nt.links.new(a_out, mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    if hasattr(m, "blend_method"):
        m.blend_method = "BLEND"
    _state["mats"][key] = m
    return m


def _clip_nodes(nt, clip, a_in):
    """clip = ('rect', x0, y0, x1, y1) or ('circle', cx, cy, r) in absolute screen px"""
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    m = nt.nodes.new("ShaderNodeMath"); m.operation = "MULTIPLY"
    nt.links.new(a_in, m.inputs[0])
    if clip[0] == "rect":
        _, x0, y0, x1, y1 = clip
        acc = None
        for comp, lo, hi in ((0, x0 * PX, x1 * PX), (1, -y1 * PX, -y0 * PX)):
            g = nt.nodes.new("ShaderNodeMath"); g.operation = "GREATER_THAN"
            nt.links.new(sep.outputs[comp], g.inputs[0]); g.inputs[1].default_value = lo
            l = nt.nodes.new("ShaderNodeMath"); l.operation = "LESS_THAN"
            nt.links.new(sep.outputs[comp], l.inputs[0]); l.inputs[1].default_value = hi
            mm = nt.nodes.new("ShaderNodeMath"); mm.operation = "MULTIPLY"
            nt.links.new(g.outputs[0], mm.inputs[0]); nt.links.new(l.outputs[0], mm.inputs[1])
            if acc is None:
                acc = mm
            else:
                m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"
                nt.links.new(acc.outputs[0], m2.inputs[0]); nt.links.new(mm.outputs[0], m2.inputs[1])
                acc = m2
        nt.links.new(acc.outputs[0], m.inputs[1])
    else:
        _, cx, cy, r = clip
        sub = nt.nodes.new("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"
        nt.links.new(geo.outputs["Position"], sub.inputs[0])
        sub.inputs[1].default_value = (cx * PX, -cy * PX, 0)
        # ignore z: multiply by (1,1,0)
        mz = nt.nodes.new("ShaderNodeVectorMath"); mz.operation = "MULTIPLY"
        nt.links.new(sub.outputs[0], mz.inputs[0]); mz.inputs[1].default_value = (1, 1, 0)
        ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"
        nt.links.new(mz.outputs[0], ln.inputs[0])
        l = nt.nodes.new("ShaderNodeMath"); l.operation = "LESS_THAN"
        nt.links.new(ln.outputs["Value"], l.inputs[0]); l.inputs[1].default_value = r * PX
        nt.links.new(l.outputs[0], m.inputs[1])
    return m.outputs[0]


# ---------------------------------------------------------------- shapes
_CLIP = [None]
_MONO = [None]


class mono:
    """with mono('#000000'):  every fill and stroke made inside uses this one colour (silhouettes)"""

    def __init__(self, color):
        self.c = color

    def __enter__(self):
        self.prev = _MONO[0]; _MONO[0] = self.c

    def __exit__(self, *a):
        _MONO[0] = self.prev


class clipping:
    """with clipping(('rect', x0,y0,x1,y1)):  every shape made inside is clipped (screen px)"""

    def __init__(self, clip):
        self.clip = clip

    def __enter__(self):
        self.prev = _CLIP[0]; _CLIP[0] = self.clip

    def __exit__(self, *a):
        _CLIP[0] = self.prev


def _curve_from_geom(name, geom, dims, widths=None):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = dims
    cu.resolution_u = 16
    for knots, closed in geom:
        if len(knots) < 2 and not closed:
            continue
        sp = cu.splines.new("BEZIER")
        sp.bezier_points.add(len(knots) - 1)
        for j, (bp, (co, hl, hr)) in enumerate(zip(sp.bezier_points, knots)):
            bp.handle_left_type = bp.handle_right_type = "FREE"
            bp.co = (co[0] * PX, -co[1] * PX, 0)
            bp.handle_left = (hl[0] * PX, -hl[1] * PX, 0)
            bp.handle_right = (hr[0] * PX, -hr[1] * PX, 0)
            if widths is not None:
                bp.radius = widths[j] if j < len(widths) else widths[-1]
        sp.use_cyclic_u = closed
    return cu


LWNORM = [None]   # None = off; (p_up, p_down): on-screen outline width = w * k**p  (k = world scale of the parent)

# ---------------------------------------------------------------- signature-style hooks
# STYLE keys (all optional):  cmap(colour)->colour  |  stroke_col: colour or fn  |  lw_mul  |  widen (screen px added to
# strokes)  |  jitter (screen px, hand-drawn wobble)  |  double (2nd jittered stroke)  |  fill_offset (dx, dy) screen px
# (print misregistration)  |  fill_alpha  |  alpha_mul
STYLE = {}


class styled:
    """with styled(cmap=..., jitter=2): everything drawn inside is re-skinned"""

    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        self.prev = dict(STYLE)
        STYLE.update(self.kw)

    def __exit__(self, *a):
        STYLE.clear()
        STYLE.update(self.prev)


def _map_col(c, fn):
    if c is None or fn is None:
        return c
    if isinstance(c, Grad):
        return Grad([(st[0], fn(st[1])) + tuple(st[2:]) for st in c.stops], c.p1, c.p2, c.radial, c.r)
    return fn(c)


def _jitter(geom, amt, seed):
    rnd = random.Random(seed)
    out = []
    for knots, closed in geom:
        ks = []
        for co, hl, hr in knots:
            dx, dy = rnd.uniform(-amt, amt), rnd.uniform(-amt, amt)
            ks.append(((co[0] + dx, co[1] + dy), (hl[0] + dx, hl[1] + dy), (hr[0] + dx, hr[1] + dy)))
        out.append((ks, closed))
    return out


def world_scale(ob):
    """uniform-ish world scale of ob (1.0 if any ancestor is currently hidden by a zero scale)"""
    k = 1.0
    while ob is not None:
        sx, sy = abs(ob.scale.x), abs(ob.scale.y)
        if sx < 1e-6 or sy < 1e-6:
            return 1.0
        k *= math.sqrt(sx * sy)
        ob = ob.parent
    return k


def shape(geom, fill=None, stroke=None, w=8, parent=None, x=0, y=0, alpha=1.0, name=None,
          caps=True, taper=None, widths=None, z=None):
    """Create a vector shape.  geom: geometry list (or 'svg d' string, or point list -> smooth closed).
    fill/stroke: colour or Grad.  w: stroke width px.  taper=(start,end) multipliers for open strokes.
    Returns the shape's root object (a group if both fill and stroke exist)."""
    if isinstance(geom, str):
        geom = path(geom)
    elif geom and isinstance(geom[0], (tuple, list)) and len(geom[0]) in (2, 3) and isinstance(geom[0][0], (int, float)):
        geom = smooth(geom, True)
    if LWNORM[0] and stroke is not None and w > 0 and parent is not None:
        k = world_scale(parent)
        p = LWNORM[0][0] if k > 1 else LWNORM[0][1]
        w = w * k ** (p - 1)
    fill_dx = fill_dy = 0.0
    fill_alpha = alpha
    if STYLE and _MONO[0] is None:
        ks = world_scale(parent) if parent is not None else 1.0
        cm = STYLE.get("cmap")
        fill, stroke = _map_col(fill, cm), _map_col(stroke, cm)
        sc = STYLE.get("stroke_col")
        if stroke is not None and sc is not None:
            stroke = sc(stroke) if callable(sc) else sc
        if STYLE.get("fill_offset") and fill is not None:
            fill_dx, fill_dy = STYLE["fill_offset"][0] / ks, STYLE["fill_offset"][1] / ks
        fill_alpha = alpha * STYLE.get("fill_alpha", 1.0)
        alpha *= STYLE.get("alpha_mul", 1.0)
        fill_alpha *= STYLE.get("alpha_mul", 1.0)
        if stroke is not None:
            w = w * STYLE.get("lw_mul", 1.0)
        if STYLE.get("jitter"):
            _state["n"] += 1
            geom_plain = geom
            geom = _jitter(geom, STYLE["jitter"] / ks, _state["n"])
            if STYLE.get("double") and stroke is not None and w > 0:
                saved = dict(STYLE)
                STYLE["double"] = False
                STYLE["cmap"] = None
                STYLE["stroke_col"] = None
                STYLE["fill_offset"] = None
                STYLE["lw_mul"] = 0.6
                STYLE["jitter"] = saved["jitter"] * 1.6
                shape(geom_plain, None, stroke, w, parent, x, y, alpha * 0.55, caps=caps)
                STYLE.clear()
                STYLE.update(saved)
    elif STYLE.get("widen") and stroke is not None:
        pass
    if STYLE.get("widen") and stroke is not None:
        ks = world_scale(parent) if parent is not None else 1.0
        w = w + STYLE["widen"] / ks
        if STYLE.get("fill_alpha") is not None:
            fill_alpha = alpha * STYLE["fill_alpha"]
    if STYLE.get("alpha_mul") and _MONO[0] is not None:
        alpha *= STYLE["alpha_mul"]
        fill_alpha = alpha
    nm = name or _name("s")
    clip = _CLIP[0]
    if _MONO[0] is not None:
        fill = _MONO[0] if fill is not None else None
        stroke = _MONO[0] if stroke is not None else None
    root = group(parent, x, y, name=nm) if (fill is not None and stroke is not None) else None
    host = root if root is not None else parent
    made = []
    if fill is not None:
        closed_geom = [(k, True) for k, c in geom]
        cu = _curve_from_geom(nm + "_f", closed_geom, "2D")
        cu.fill_mode = "BOTH"
        ob = bpy.data.objects.new(nm + "_f", cu)
        _link(ob, host)
        _place(ob, host, (0 if root else x) + fill_dx, (0 if root else y) + fill_dy)
        ob.data.materials.append(material(fill, fill_alpha, clip))
        made.append(ob)
    if stroke is not None and w > 0:
        wl = None
        if widths is not None or taper is not None:
            n = max(len(k) for k, c in geom)
            if widths is None:
                widths = [taper[0] + (taper[1] - taper[0]) * i / max(1, n - 1) for i in range(n)]
            wl = widths
        cu = _curve_from_geom(nm + "_s", geom, "3D", wl)
        cu.bevel_depth = w / 2 * PX
        cu.bevel_resolution = 3
        cu.fill_mode = "FULL"
        cu.twist_mode = "Z_UP"
        ob = bpy.data.objects.new(nm + "_s", cu)
        _link(ob, host)
        _place(ob, host, 0 if root else x, 0 if root else y)
        ob.scale.z = 0.001
        mat = material(stroke, alpha, clip)
        ob.data.materials.append(mat)
        made.append(ob)
        if caps:
            ends = []
            for knots, closed in geom:
                if not closed and len(knots) >= 2:
                    w0 = (wl[0] if wl else 1) * w / 2
                    w1 = (wl[len(knots) - 1] if wl and len(wl) >= len(knots) else (wl[-1] if wl else 1)) * w / 2
                    ends += circle(*knots[0][0], w0) + circle(*knots[-1][0], w1)
            if ends:
                cu2 = _curve_from_geom(nm + "_c", ends, "2D")
                cu2.fill_mode = "BOTH"
                oc = bpy.data.objects.new(nm + "_c", cu2)
                _link(oc, host)
                oc.location = ob.location.copy()
                oc.data.materials.append(mat)
                made.append(oc)
    if root is not None:
        return root
    return made[0] if len(made) == 1 else _wrap(made, parent)


def _wrap(objs, parent):
    if not objs:
        return None
    return objs[0]


def stroke(geom, color="#000000", w=8, parent=None, **kw):
    """open (or closed) outline only"""
    if isinstance(geom, list) and geom and isinstance(geom[0], (tuple, list)) and len(geom[0]) in (2, 3) \
            and isinstance(geom[0][0], (int, float)):
        geom = smooth(geom, closed=False)
    return shape(geom, None, color, w, parent, **kw)


def descendants(ob):
    out = []
    for c in ob.children:
        out.append(c)
        out.extend(descendants(c))
    return out


# ---------------------------------------------------------------- text
def font(name):
    f = _state["fonts"].get(name)
    if f is None:
        f = bpy.data.fonts.load(os.path.join(FONTS, name))
        _state["fonts"][name] = f
    return f


FONT_TITLE = "BubblegumSans-Regular.ttf"
FONT_HAND = "PatrickHand-Regular.ttf"
FONT_SANS = "OpenSans-Bold.ttf"
FONT_SANS_SEMI = "OpenSans-SemiBold.ttf"
FONT_ROUND = "Fredoka-SemiBold.ttf"


def text(s, x=0, y=0, size=60, fnt=FONT_SANS, fill="#000000", outline=None, ow=0, parent=None,
         align="CENTER", valign="CENTER", spacing=1.0, alpha=1.0, italic=False, rot=0):
    g = group(parent, x, y, rot=rot)
    if STYLE and _MONO[0] is None:
        fill, outline = _map_col(fill, STYLE.get("cmap")), _map_col(outline, STYLE.get("cmap"))
    if _MONO[0] is not None:
        fill = _MONO[0]
        outline = _MONO[0] if outline is not None else None
        if STYLE.get("alpha_mul"):
            alpha *= STYLE["alpha_mul"]
    if STYLE.get("widen") and outline is not None:
        ow = ow + STYLE["widen"] / 2
    layers = []
    if outline is not None and ow > 0:
        layers.append((outline, ow))
    layers.append((fill, 0))
    for col, off in layers:
        cu = bpy.data.curves.new(_name("t"), "FONT")
        cu.body = s
        cu.font = font(fnt)
        cu.size = size * PX
        cu.align_x = align
        cu.align_y = valign
        cu.space_character = spacing
        cu.shear = 0.2 if italic else 0
        cu.resolution_u = 6
        if off:
            cu.bevel_depth = off * PX
            cu.bevel_resolution = 3
        ob = bpy.data.objects.new(cu.name, cu)
        _link(ob, g)
        _place(ob, g, 0, 0)
        if off:
            ob.scale.z = 0.001
        ob.data.materials.append(material(col, alpha, _CLIP[0]))
    return g


# ---------------------------------------------------------------- images
def image(file, x=0, y=0, w=400, h=None, parent=None, alpha=1.0, anchor="center"):
    """textured plane; (x,y) = centre (anchor='center') or top-left ('tl')"""
    p = file if os.path.isabs(file) else os.path.join(PHOTOS, file)
    img = _state["imgs"].get(p) or bpy.data.images.load(p)
    _state["imgs"][p] = img
    iw, ih = img.size
    if h is None:
        h = w * ih / iw
    ox, oy = (0, 0) if anchor == "center" else (w / 2, h / 2)
    me = bpy.data.meshes.new(_name("img"))
    hw, hh = w / 2 * PX, h / 2 * PX
    me.from_pydata([(-hw, -hh, 0), (hw, -hh, 0), (hw, hh, 0), (-hw, hh, 0)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for li, (u, v) in zip(range(4), [(0, 0), (1, 0), (1, 1), (0, 1)]):
        uv.data[li].uv = (u, v)
    ob = bpy.data.objects.new(me.name, me)
    _link(ob, parent)
    _place(ob, parent, x + ox, y + oy)
    m = bpy.data.materials.new(_name("mi"))
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Cubic"
    tex.extension = "CLIP"
    em = nt.nodes.new("ShaderNodeEmission")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    oi = nt.nodes.new("ShaderNodeObjectInfo")
    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"
    m2 = nt.nodes.new("ShaderNodeMath"); m2.operation = "MULTIPLY"
    nt.links.new(tex.outputs["Color"], em.inputs[0])
    nt.links.new(tex.outputs["Alpha"], m1.inputs[0]); m1.inputs[1].default_value = alpha
    nt.links.new(m1.outputs[0], m2.inputs[0]); nt.links.new(oi.outputs["Alpha"], m2.inputs[1])
    a = m2.outputs[0]
    if _CLIP[0]:
        a = _clip_nodes(nt, _CLIP[0], a)
    nt.links.new(a, mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    me.materials.append(m)
    ob["w"], ob["h"] = w, h
    return ob


# ---------------------------------------------------------------- animation
_INTERP = {
    "const": ("CONSTANT", None, None), "lin": ("LINEAR", None, None), "ease": ("BEZIER", None, None),
    "in": ("QUAD", "EASE_IN", None), "out": ("QUAD", "EASE_OUT", None), "inout": ("SINE", "EASE_IN_OUT", None),
    "back": ("BACK", "EASE_OUT", None), "bounce": ("BOUNCE", "EASE_OUT", None),
    "elastic": ("ELASTIC", "EASE_OUT", None), "cin": ("CUBIC", "EASE_IN", None), "cout": ("CUBIC", "EASE_OUT", None),
    "expo": ("EXPO", "EASE_OUT", None),
}


def _set_interp(ob, path_, frame, how):
    ad = ob.animation_data
    if not ad or not ad.action:
        return
    it, ease, _ = _INTERP.get(how, _INTERP["ease"])
    for fc in ad.action.fcurves:
        if fc.data_path != path_:
            continue
        for kp in fc.keyframe_points:
            if abs(kp.co.x - frame) < 0.01:
                kp.interpolation = it
                if ease:
                    kp.easing = ease
                if it == "BEZIER":
                    kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"


def key(ob, f, x=None, y=None, rot=None, s=None, sx=None, sy=None, alpha=None, ease="ease"):
    """keyframe transform at absolute frame f.  x,y px (parent space), rot deg clockwise."""
    f = int(f)
    if x is not None:
        ob.location.x = x * PX
    if y is not None:
        ob.location.y = -y * PX
    if x is not None or y is not None:
        ob.keyframe_insert("location", frame=f); _set_interp(ob, "location", f, ease)
    if rot is not None:
        ob.rotation_euler.z = -math.radians(rot)
        ob.keyframe_insert("rotation_euler", index=2, frame=f); _set_interp(ob, "rotation_euler", f, ease)
    if s is not None or sx is not None or sy is not None:
        if s is not None:
            sx = sx if sx is not None else s
            sy = sy if sy is not None else s
        if sx is not None:
            ob.scale.x = sx
        if sy is not None:
            ob.scale.y = sy
        ob.keyframe_insert("scale", frame=f); _set_interp(ob, "scale", f, ease)
    if alpha is not None:
        fade_key(ob, f, alpha, ease)


def pos(ob):
    """current (x, y) in px"""
    return (ob.location.x / PX, -ob.location.y / PX)


def fade_key(ob, f, a, ease="lin"):
    for o in [ob] + descendants(ob):
        if o.type in ("CURVE", "FONT", "MESH"):
            o.color[3] = a
            o.keyframe_insert("color", index=3, frame=int(f))
            _set_interp(o, "color", int(f), ease)


def fade(ob, f0, f1, a0=0.0, a1=1.0, ease="lin"):
    fade_key(ob, f0, a0, ease)
    fade_key(ob, f1, a1, ease)


def set_alpha(ob, a):
    for o in [ob] + descendants(ob):
        if o.type in ("CURVE", "FONT", "MESH"):
            o.color[3] = a


def show(ob, on=None, off=None, start_visible=None):
    """visibility by scaling x/y to 0 (constant keys).  on/off: absolute frames (or None)."""
    sx, sy = ob.scale.x or 1, ob.scale.y or 1
    if start_visible is None:
        start_visible = on is None
    ob.scale = (sx if start_visible else 0, sy if start_visible else 0, 1)
    ob.keyframe_insert("scale", frame=-10000); _set_interp(ob, "scale", -10000, "const")
    if on is not None:
        ob.scale = (sx, sy, 1); ob.keyframe_insert("scale", frame=int(on)); _set_interp(ob, "scale", int(on), "const")
    if off is not None:
        ob.scale = (0, 0, 1); ob.keyframe_insert("scale", frame=int(off)); _set_interp(ob, "scale", int(off), "const")


def visible_between(ob, spans):
    """spans: list of (on_frame, off_frame) -> constant scale keys"""
    sx, sy = ob.scale.x or 1, ob.scale.y or 1
    ob.scale = (0, 0, 1); ob.keyframe_insert("scale", frame=-10000)
    for a, b in spans:
        ob.scale = (sx, sy, 1); ob.keyframe_insert("scale", frame=int(a))
        ob.scale = (0, 0, 1); ob.keyframe_insert("scale", frame=int(b))
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == "scale":
            for kp in fc.keyframe_points:
                kp.interpolation = "CONSTANT"


class Switch:
    """A set of alternative sub-groups (e.g. mouth shapes); exactly one visible at a time.
    sw.add('open', grp) ... sw.at(frame, 'open')"""

    def __init__(self, default=None):
        self.opts, self.timeline, self.default = {}, [], default

    def add(self, name, ob):
        self.opts[name] = ob
        if self.default is None:
            self.default = name
        return ob

    def at(self, f, name):
        self.timeline.append((int(f), name))

    def finalize(self):
        tl = sorted(self.timeline)
        for name, ob in self.opts.items():
            sx, sy = ob.scale.x or 1, ob.scale.y or 1
            vis0 = (name == self.default)
            ob.scale = (sx if vis0 else 0, sy if vis0 else 0, 1)
            ob.keyframe_insert("scale", frame=-10000)
            for f, n in tl:
                v = n == name
                ob.scale = (sx if v else 0, sy if v else 0, 1)
                ob.keyframe_insert("scale", frame=f)
            if ob.animation_data:
                for fc in ob.animation_data.action.fcurves:
                    if fc.data_path == "scale":
                        for kp in fc.keyframe_points:
                            kp.interpolation = "CONSTANT"


_SWITCHES = []


def switch(default=None):
    s = Switch(default)
    _SWITCHES.append(s)
    return s


def finalize():
    for s in _SWITCHES:
        s.finalize()
    _SWITCHES.clear()
    finalize_layers()


# ---------------------------------------------------------------- camera
def cam(f, cx=W / 2, cy=H / 2, zoom=1.0, rot=0, ease="ease"):
    """camera centre (screen px) and zoom (1 = full 1920 frame) at absolute frame f"""
    co = bpy.context.scene.camera
    co.location.x, co.location.y = cx * PX, -cy * PX
    co.data.ortho_scale = W * PX / zoom
    co.rotation_euler.z = -math.radians(rot)
    co.keyframe_insert("location", frame=int(f)); _set_interp(co, "location", int(f), ease)
    co.keyframe_insert("rotation_euler", index=2, frame=int(f)); _set_interp(co, "rotation_euler", int(f), ease)
    co.data.keyframe_insert("ortho_scale", frame=int(f))
    ad = co.data.animation_data
    for fc in ad.action.fcurves:
        for kp in fc.keyframe_points:
            if abs(kp.co.x - f) < .01:
                it, e, _ = _INTERP.get(ease, _INTERP["ease"])
                kp.interpolation = it
                if e:
                    kp.easing = e


def shake(f0, f1, amp=12, cx=W / 2, cy=H / 2, zoom=1.0, every=1, seed=1, decay=True):
    rnd = random.Random(seed)
    n = max(1, (f1 - f0) // every)
    for i in range(n):
        k = 1 - i / n if decay else 1
        cam(f0 + i * every, cx + rnd.uniform(-amp, amp) * k, cy + rnd.uniform(-amp, amp) * k, zoom, ease="const")
    cam(f1, cx, cy, zoom, ease="const")


def wobble(ob, f0, f1, amp=3, every=3, seed=2, rot=0.0):
    """jittery hand-animated shiver (constant keys every few frames)"""
    rnd = random.Random(seed)
    bx, by = pos(ob)
    br = -math.degrees(ob.rotation_euler.z)
    for f in range(int(f0), int(f1), every):
        key(ob, f, bx + rnd.uniform(-amp, amp), by + rnd.uniform(-amp, amp),
            rot=br + rnd.uniform(-rot, rot) if rot else None, ease="const")
    key(ob, f1, bx, by, rot=br if rot else None, ease="const")


def bob(ob, f0, f1, amp=6, period=1.0, axis="y", phase=0.0):
    """smooth sine bob (keys every 3 frames)"""
    bx, by = pos(ob)
    for f in range(int(f0), int(f1) + 1, 3):
        t = (f - f0) / FPS
        d = amp * math.sin(2 * math.pi * (t / period) + phase)
        if axis == "y":
            key(ob, f, bx, by + d, ease="lin")
        elif axis == "x":
            key(ob, f, bx + d, by, ease="lin")
        else:
            key(ob, f, rot=d, ease="lin")
