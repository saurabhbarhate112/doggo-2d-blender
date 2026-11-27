"""On-screen typography & info graphics in the channel's style."""
from .core import *
import json

INK = "#111111"


def caption(s, parent=None, y=1000, size=58, color="#ffffff", alpha=0.95, x=960):
    """bottom-centre bold caption used over scenes (e.g. 'MANTIS VISION', 'CAVITATION BUBBLE')"""
    return text(s, x, y, size, FONT_SANS, color, parent=parent, alpha=alpha)


def title(lines, parent=None, x=960, y=110, size=120, gap=None):
    """comic title (white fill, thick black outline), e.g. ['CHALLENGER 1', 'MANTIS SHRIMP']"""
    g = group(parent, x, y)
    gap = gap or size * 0.82
    out = []
    for i, ln in enumerate(lines):
        sz = size if i == 0 else size * 0.82
        out.append(text(ln, 0, i * gap, sz, FONT_TITLE, "#ffffff", INK, sz * 0.085, g))
    from types import SimpleNamespace
    return SimpleNamespace(root=g, lines=out)


def credit_of(key):
    try:
        c = json.load(open(os.path.join(PHOTOS, "credits.json"), encoding="utf8"))[key]
        a = c["author"]
        a = a.split(",")[0].split("(")[0].strip()
        return a[:40]
    except Exception:
        return ""


def photo(key, parent=None, x=960, y=500, w=900, h=None, crop=None, blur=0, border=None):
    """a photo (assets/photos/<key>.jpg) centred at x,y with the author credit in the bottom-left corner.
    crop=(x0,y0,x1,y1) fractions, blur=radius px; pre-processed with PIL into assets/photos/_cache."""
    from PIL import Image, ImageFilter
    src = os.path.join(PHOTOS, key + ".jpg")
    tag = key
    if crop or blur:
        im = Image.open(src).convert("RGB")
        if crop:
            W0, H0 = im.size
            im = im.crop((int(crop[0] * W0), int(crop[1] * H0), int(crop[2] * W0), int(crop[3] * H0)))
        if blur:
            im = im.filter(ImageFilter.GaussianBlur(blur))
        os.makedirs(os.path.join(PHOTOS, "_cache"), exist_ok=True)
        tag = f"{key}_{'_'.join(str(c) for c in (crop or []))}_{blur}".replace(".", "p")
        src = os.path.join(PHOTOS, "_cache", tag + ".jpg")
        if not os.path.exists(src):
            im.save(src, quality=92)
    g = group(parent, x, y)
    ob = image(src, 0, 0, w, h, g)
    hh = ob["h"]
    if border:
        shape(rect(-w / 2, -hh / 2, w, hh), None, border, 6, g)
    cr = credit_of(key)
    if cr:
        text(cr, -w / 2 + 12, hh / 2 - 16, 17, FONT_SANS_SEMI, "#ffffff", parent=g, align="LEFT", alpha=0.9)
    g["h"] = hh
    return g


def photo_card(key, name, sci=None, parent=None, x=960, y=470, w=960, crop=None):
    """photo + big black name + grey italic scientific name below (white background shot)"""
    g = group(parent, x, 0)
    p = photo(key, g, 0, y, w, crop=crop)
    hh = p["h"]
    text(name, 0, y + hh / 2 + 58, 64, FONT_SANS, INK, parent=g)
    if sci:
        text(sci, 0, y + hh / 2 + 118, 40, FONT_SANS_SEMI, "#c8c8c8", parent=g, italic=True)
    return g


def label(s, x, y, side="right", parent=None, size=30, lead=50, color=INK):
    """diagram label with a short leader line ('— cephalothorax')"""
    g = group(parent, x, y)
    if side == "right":
        stroke(line((0, 0), (lead, 0)), color, 3, g)
        text(s, lead + 10, 0, size, FONT_SANS_SEMI, color, parent=g, align="LEFT")
    else:
        stroke(line((0, 0), (-lead, 0)), color, 3, g)
        text(s, -lead - 10, 0, size, FONT_SANS_SEMI, color, parent=g, align="RIGHT")
    return g


def stage_title(s, parent=None, x=1440, y=650, size=110):
    return text(s, x, y, size, FONT_HAND, INK, parent=parent)


def stage_circles(parent=None, x0=1100, y=835, r=95, gap=228, n=4):
    """four grey-rimmed circles; returns (group, centres)"""
    g = group(parent)
    cs = [(x0 + i * gap, y) for i in range(n)]
    for c in cs:
        shape(circle(c[0], c[1], r), None, "#cfcfcf", 12, g)
    return g, cs


def circle_photo(key, cx, cy, r, parent=None, blur=8, dark=0.25):
    """photo masked to a circle (used in the life-cycle row)"""
    with clipping(("circle", cx, cy, r)):
        g = photo(key, parent, cx, cy, r * 2.4, blur=blur)
    return g


def number_text(s, x, y, size=70, parent=None, color=INK, fnt=FONT_SANS):
    return text(s, x, y, size, fnt, color, parent=parent)
