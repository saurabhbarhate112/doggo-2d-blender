"""Review sheets: every character, prop and set made for the toilet-paper video (one page per shot)."""
import math
import bpy
from mathutils import Vector
from doggo.core import *
from doggo.hosts import Caveman, face_part
from doggo.people import Person
from doggo.chars import Stickman
from doggo import ancient as A
from doggo import tpsets as S
from videos.tp.sec1 import TOGA, GREEK
from videos.tp.sec2 import SCHOLAR, EMPEROR, TRAVELER, ARCH, HENRY, GROOM
from videos.tp.sec3 import FARMER, GENT, LADY, aloe, flag, sub_button

INK = "#111111"


def page(title, sub=None):
    shape(rect(-300, -300, 2520, 1700), "#fffaf0")
    text(title, 960, 60, 76, FONT_TITLE, "#ffffff", INK, 6)
    if sub:
        text(sub, 960, 118, 34, FONT_HAND, "#555555")


def grid(items, cols, x0=40, y0=160, w=1840, h=900, lab_size=28, bg=True):
    rows = (len(items) + cols - 1) // cols
    cw, ch = w / cols, h / rows
    for i, (name, fn) in enumerate(items):
        cx = x0 + (i % cols + 0.5) * cw
        cy = y0 + (i // cols + 0.5) * ch
        if bg:
            shape(rrect(cx - cw / 2 + 6, cy - ch / 2 + 6, cw - 12, ch - 12, 18), "#ffffff", "#e3dccb", 4)
        with clipping(("rect", cx - cw / 2 + 8, cy - ch / 2 + 8, cx + cw / 2 - 8, cy + ch / 2 - 8)):
            fn(cx, cy - lab_size * 0.6, cw, ch - lab_size * 1.6)
        text(name, cx, cy + ch / 2 - lab_size * 0.9, lab_size, FONT_TITLE, INK)


def stand(f, s):
    """standing thing with origin at feet: fit into cell"""
    return lambda cx, cy, cw, ch: f(None, cx, cy + ch * 0.45, s)


def centre(f, s, **kw):
    return lambda cx, cy, cw, ch: f(None, cx, cy, s, **kw)


# ------------------------------------------------------------------ pages
def p_cast1():
    page("CAST 1 - GRUG + YOU", "host poses & expressions, lip-flap mouths, the stickman")
    poses = [("hip", dict(arms="hip")), ("club", dict(arms="club")), ("point", dict(arms="hip|point")),
             ("present", dict(arms="hip|present")), ("thumbs up", dict(arms="hip|thumbs", eyes="happy")),
             ("shrug", dict(arms="shrug", brows="raised", mouth="smirk")), ("clap", dict(arms="clap", eyes="laugh", mouth="laugh")),
             ("hold sign", dict(arms="hip|sign")), ("pinch nose", dict(arms="nose|hip", eyes="squint", mouth="wobble")),
             ("facepalm", dict(arms="facepalm|hip", eyes="shock", mouth="o")), ("shocked", dict(arms="up", eyes="shock", mouth="shout")),
             ("crying", dict(arms="hip|chest", eyes="cry", brows="worried", mouth="wobble"))]
    grid([(n, (lambda kw: lambda cx, cy, cw, ch: Caveman(None, cx, cy + ch * 0.48, ch / 1080, **kw))(kw)) for n, kw in poses], 6,
         y0=150, h=600)
    st = [("sit (toilet)", dict(legs="sit", arms="reach")), ("scream", dict(arms="face", eyes="wide", mouth="scream")),
          ("run", dict(legs="run", arms="flail", eyes="spiral", mouth="scream")), ("shiver", dict(arms="shiver", eyes="worried", mouth="grit")),
          ("pray", dict(arms="pray", eyes="closed", mouth="wobble")), ("point", dict(arms="point", eyes="dot", mouth="smile")),
          ("hands on hips", dict(arms="hips", eyes="side")), ("cross", dict(arms="cross", eyes="dot", mouth="flat"))]
    grid([(n, (lambda kw: lambda cx, cy, cw, ch: Stickman(None, cx, cy + ch * 0.46, ch / 440, **kw))(kw)) for n, kw in st], 8,
         y0=760, h=300, lab_size=24)


def p_cast2():
    page("CAST 2 - ANCIENT PEOPLE", "one costumed-person rig, same pose & face vocabulary as Grug")
    people = [("Roman", TOGA), ("Greek sage", GREEK), ("rich Greek", dict(outfit="chiton", color="#7a3fd2", color2="#f2c230", hat="laurel",
                                                                           hair="curly", hair_col="#3a2a1f")),
              ("doctor", dict(outfit="labcoat", color="#ffffff", color2="#bfe3ff", hair="short")),
              ("doctor 2", dict(outfit="labcoat", color="#ffffff", color2="#ffd0c8", hair="bun", hair_col="#8a4a2a")),
              ("archaeologist", ARCH), ("historian", dict(outfit="tweed", color="#8a6a3a", color2="#ffffff", hair="bald", hair_col="#bbbbbb",
                                                          beard="full", beard_col="#bbbbbb")),
              ("hazmat scientist", dict(outfit="hazmat", color="#f2c230", hat="hazmat", hair="none", blush=False)),
              ("scholar Yan", SCHOLAR), ("emperor", EMPEROR), ("paper maker", dict(outfit="tunic", color="#5b8def", color2="#ffffff",
                                                                                   hair="queue", hair_col="#1d1d24")),
              ("Arab traveller", TRAVELER), ("knight", dict(outfit="armor", color="#c43a3a", color2="#ffffff", hat="helmet")),
              ("Henry VIII", HENRY), ("Groom of the Stool", GROOM),
              ("Rabelais", dict(outfit="robe", color="#2c2c34", color2="#7a2a2a", hat="beret", hat_col="#2c2c34", hair="short",
                                hair_col="#3a2a1f", beard="goatee")),
              ("young giant", dict(outfit="tunic", color="#5b8def", color2="#ffffff", hair="curly", hair_col="#c4702a", chubby=True)),
              ("farmer", FARMER), ("Joseph Gayetty", GENT), ("1930s ad lady", LADY)]
    grid([(n, (lambda kw: lambda cx, cy, cw, ch: Person(None, cx, cy + ch * 0.47, ch / 1100, arms="hip|wave", mouth="grin", **kw))(kw))
          for n, kw in people], 10, y0=150, h=900, lab_size=24)


def fit_build(build, cx, cy, cw, ch, pad=0.9):
    """build(g) at the origin, then scale/move g so its real bounding box fills the cell"""
    g = group(None, 0, 0)
    build(g)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    xs, ys = [], []
    for o in descendants(g):
        if o.type in ("CURVE", "FONT", "MESH"):
            oe = o.evaluated_get(dg)
            for c in oe.bound_box:
                w = o.matrix_world @ Vector(c)
                xs.append(w.x / PX)
                ys.append(-w.y / PX)
    if not xs:
        return g
    bw, bh = max(xs) - min(xs), max(ys) - min(ys)
    k = min(cw * pad / max(bw, 1), ch * pad / max(bh, 1))
    mx, my = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    g.scale = (k, k, 1)
    g.location.x = (cx - mx * k) * PX
    g.location.y = -(cy - my * k) * PX
    return g


def fitgrid(items, cols, x0=40, y0=150, w=1840, h=910, lab_size=26):
    rows = (len(items) + cols - 1) // cols
    cw, ch = w / cols, h / rows
    for i, (name, build) in enumerate(items):
        cx = x0 + (i % cols + 0.5) * cw
        cy = y0 + (i // cols + 0.5) * ch
        shape(rrect(cx - cw / 2 + 6, cy - ch / 2 + 6, cw - 12, ch - 12, 18), "#ffffff", "#e3dccb", 4)
        fit_build(build, cx, cy - lab_size * 0.7, cw - 16, ch - lab_size * 2.0)
        text(name, cx, cy + ch / 2 - lab_size * 0.85, lab_size, FONT_TITLE, INK)


def p_animals():
    page("ANIMALS & CREATURES")
    items = [("goose (angry)", lambda g: A.goose(g, 0, 0, 1, "angry")),
             ("goose (HONK)", lambda g: A.goose(g, 0, 0, 1, "angry", honk=True)),
             ("goose + lawsuit", lambda g: A.goose(g, 0, 0, 1, "angry", briefcase=True)),
             ("cat (hiss)", lambda g: A.cat(g, 0, 0, 1, "hiss")), ("rat in a toga", lambda g: A.rat(g)), ("snake", lambda g: A.snake(g)),
             ("spider", lambda g: A.spider(g, 0, 0, 1, thread=200)), ("camel", lambda g: A.camel(g)), ("fly", lambda g: A.fly(g)),
             ("parasite egg", lambda g: A.worm_egg(g, 0, 0, 1, 0, "happy")), ("egg (waving)", lambda g: A.worm_egg(g, 0, 0, 1, 0, "wave")),
             ("egg travelling", lambda g: A.worm_egg(g, 0, 0, 1, 0, "wave", suitcase=True, hat=True))]
    fitgrid(items, 6)


def _tablet(g):
    shape(rrect(-200, -140, 400, 280, 50), "#a9adb8", INK, 12, g)
    text("NEWS", 0, 0, 120, FONT_TITLE, "#4a4d57", parent=g)


def p_props1():
    page("PROPS 1 - BATHROOM, STONE AGE, GREECE, ROME")
    items = [("toilet", lambda g: A.toilet(g)), ("holder: empty", lambda g: A.tp_holder(g, 0, 0, 1, "empty")),
             ("holder: full", lambda g: A.tp_holder(g, 0, 0, 1, "full")), ("roll", lambda g: A.tp_roll(g)),
             ("empty tube", lambda g: A.tp_roll(g, 0, 0, 1, "empty")), ("perforated", lambda g: A.tp_roll(g, 0, 0, 1, "perforated")),
             ("splinter roll", lambda g: A.tp_roll(g, 0, 0, 1, "hedgehog")),
             ("mystery roll", lambda g: A.tp_roll(g, 0, 0, 1, "full", label="???")),
             ("leaf", lambda g: A.leaf(g)), ("mullein leaf", lambda g: A.leaf(g, 0, 0, 1, 0, "mullein")),
             ("stinging nettle", lambda g: A.leaf(g, 0, 0, 1, 0, "nettle", face={"eyes": "half", "brows": "angry", "mouth": "grin"})),
             ("cowboy leaf", lambda g: (A.leaf(g, 0, 0, 1, 0, "mullein", face={"eyes": "half", "mouth": "smirk"}),
                                        A.cowboy_hat(g, 0, -190, 1.1, -8))),
             ("grass", lambda g: A.grass(g)), ("moss", lambda g: A.moss(g)), ("pebble", lambda g: A.pebble(g)),
             ("snowball", lambda g: A.snowball(g)), ("pine", lambda g: A.pine(g)), ("pottery shard", lambda g: A.shard(g)),
             ("garlic", lambda g: A.garlic(g)), ("Greek cup", lambda g: A.kylix(g)), ("column", lambda g: A.column(g)),
             ("masks", lambda g: (A.mask(g, -100, 0, 1, "comedy", -10), A.mask(g, 100, 0, 1, "tragedy", 10))),
             ("Roman latrine", lambda g: A.latrine_bench(g, 0, 0, 900, 3)), ("sponge on a stick", lambda g: A.tersorium(g, 0, 0, 1, 20)),
             ("gas flame", lambda g: A.flame(g)), ("Fortuna altar", lambda g: A.fortuna(g)), ("stone tablet", _tablet),
             ("timeline", lambda g: A.timeline_bar(g, 0, 0, 900))]
    fitgrid(items, 7)


def _props2_items():
    return [("hygiene stick", lambda g: A.hygiene_stick(g, 0, 0, 1, 30)),
             ("...used", lambda g: A.hygiene_stick(g, 0, 0, 1, 30, poop=True)),
             ("microscope", lambda g: A.microscope(g)), ("tweezers", lambda g: A.tweezers(g, 0, 0, 1, 20)),
             ("paper sheet", lambda g: A.paper_sheet(g, 0, 0, 240, 300, 4, lines=4)), ("perfume cloud", lambda g: A.perfume_cloud(g)),
             ("scroll", lambda g: A.scroll(g, 0, 0, 1, 0, None, vertical_lines=5)), ("ink brush", lambda g: A.brush(g, 0, 0, 1, 30)),
             ("castle + garderobe", lambda g: A.castle(g)), ("hay", lambda g: A.hay(g)), ("old wool", lambda g: A.wool(g)),
             ("rag", lambda g: A.rag(g)), ("velvet close stool", lambda g: A.close_stool(g)),
             ("basin + towel", lambda g: (A.basin(g, -80, 40), A.towel(g, 120, -20))),
             ("book", lambda g: A.book(g, 0, 0, 1, 0, "GARGANTUA")), ("quill", lambda g: A.quill(g, 0, 0, 1, 20)),
             ("pillow", lambda g: A.pillow(g)), ("fancy hat", lambda g: A.fancy_hat(g)), ("outhouse", lambda g: A.outhouse(g)),
             ("corn cobs", lambda g: [A.corn_cob(g, -130 + k * 130, 0, 1, 8, c) for k, c in enumerate(("dry", "red", "white"))]),
             ("almanac + hole", lambda g: A.almanac(g)), ("newspaper", lambda g: A.newspaper(g)),
             ("Sears catalogue", lambda g: A.catalog(g)), ("glossy pages", lambda g: A.catalog(g, 0, 0, 1, 0, True, True)),
             ("Gayetty paper", lambda g: A.gayetty_box(g)), ("aloe", lambda g: aloe(g, 0, 0)),
             ("gavel", lambda g: A.gavel(g, 0, 0, 1, -20)), ("stamp", lambda g: A.stamp(g, 0, 0, "OVER")),
             ("trophy", lambda g: A.trophy(g)), ("podium", lambda g: A.podium(g)), ("magnifier", lambda g: A.magnifier(g)),
             ("resume", lambda g: A.resume(g)), ("BMJ journal", lambda g: A.journal(g)), ("bidet", lambda g: A.bidet(g, 0, 0, 1, True)),
             ("hand shower", lambda g: A.hand_shower(g, 0, 0, 1, -20)), ("water jug (lota)", lambda g: A.lota(g)),
             ("Japanese panel", lambda g: A.jp_panel(g)), ("globe", lambda g: A.globe(g, 0, 0, 200)),
             ("time portal", lambda g: A.portal_ring(g)), ("subscribe", lambda g: sub_button(g, 0, 0))]


def p_props2():
    page("PROPS 2 - CHINA, MEDIEVAL, FARM")
    fitgrid(_props2_items()[:20], 5)


def p_props3():
    page("PROPS 3 - FARM, 1850s, MODERN")
    fitgrid(_props2_items()[20:], 5)


def p_sets():
    page("SETS (backgrounds)")
    sets = [("bathroom", S.bathroom), ("time portal", S.vortex), ("Ice Age", S.ice_age), ("meadow + stream", lambda g: S.meadow(g, 900)),
            ("cave", S.cave_inside), ("Greece", S.greece), ("symposium", lambda g: S.interior(g, "#f0d7a8", "#1e1a18", "#c9a87a")),
            ("theatre", S.theater), ("lab", S.lab), ("Rome", S.rome_city), ("Roman latrine", S.rome_latrine_room),
            ("sewer", lambda g: (S.rome_latrine_room(g), S.sewer(g, 380))), ("China palace", S.china_palace),
            ("Silk Road desert", S.desert), ("old map", S.parchment), ("castle sky", S.castle_scene), ("stone hall", S.stone_room),
            ("Tudor palace", S.tudor_room), ("study", S.study), ("farm", S.farm), ("outhouse planks", S.planks),
            ("1850s poster", S.sepia), ("space", S.space), ("stage", S.stage), ("Japanese bathroom", S.jp_bathroom)]
    cols, rows = 6, 5
    cw, ch = 1840 / cols, 920 / rows
    sc = min((cw - 16) / 1920, (ch - 34) / 1080)
    for i, (name, fn) in enumerate(sets):
        cx = 40 + (i % cols + 0.5) * cw
        cy = 150 + (i // cols + 0.5) * ch - 12
        x0, y0 = cx - 1920 * sc / 2, cy - 1080 * sc / 2
        with clipping(("rect", x0, y0, x0 + 1920 * sc, y0 + 1080 * sc)):
            g = group(None, x0, y0, s=sc)
            fn(g)
        shape(rect(x0, y0, 1920 * sc, 1080 * sc), None, INK, 4)
        text(name, cx, y0 + 1080 * sc + 15, 22, FONT_TITLE, INK)


def p_ui():
    page("ON-SCREEN CARDS")
    g = group(None, 0, 0)
    c = S.level_card(3, "ANCIENT ROME", None, 210)
    S.meter_card([("COMFORT", 6), ("HYGIENE", "please don't ask")], None, 450, 640, 0.8)
    board, _ = S.menu_board([("Leaves", "free", None), ("Moss", "1 shell", None), ("Snow", "free", None)], None, 1400, 640, 0.62,
                            "STONE AGE MENU")
    S.burst(None, 1000, 950, "OH NO!", 0.8, -8, "#ff5a4a", "#ffffff", 100)
    S.label_tag("GRUG  (caveman)", 450, 960, size=50, fill="#ffe2b8")
    A.stamp(None, 1500, 980, "HEMORRHOIDS", 0.6, -10)


SHOTS = [(0, 1, p_cast1), (1, 2, p_cast2), (2, 3, p_animals), (3, 4, p_props1), (4, 5, p_props2), (5, 6, p_props3), (6, 7, p_sets), (7, 8, p_ui)]
