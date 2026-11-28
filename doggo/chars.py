"""Characters: the white Dog narrator and the Stickman ("you").

Both are built from strokes/fills in their own local coordinate space with the origin at the
feet (ground contact, horizontally centred).  Default sizes:
    Dog      ~ 960 local px tall  -> s=0.5 gives the usual ~480 px tall dog on a 1080p frame
    Stickman ~ 400 local px tall  -> s=1 is the usual medium shot
Expressions / poses are Switch slots: char.set(t_local, eyes='wide', mouth='o', arms='point')
"""
from .core import *

INK = "#111111"
WHITE = "#ffffff"
COLLAR = "#ff1a1a"
TONGUE = "#f7a1ad"


class Character:
    slots = {}

    BAND = 60   # z slots reserved per expression slot so later-built options stay in place

    def ensure(self, slot, val):
        sw = self.sw[slot]
        if val not in sw.opts:
            from . import core as _c
            saved = _c._state["z"]
            _c._state["z"] = self.slot_z[slot]
            g = group(self.slot_parent[slot], name=f"{slot}_{val}")
            self.build_option(slot, val, g)
            _c._state["z"] = saved
            sw.add(val, g)
        return sw.opts[val]

    def set(self, t, **kw):
        """t: shot-local seconds"""
        for slot, val in kw.items():
            self.ensure(slot, val)
            self.sw[slot].at(T(t), val)

    def _init_slots(self, defaults):
        from . import core as _c
        if not hasattr(self, "sw"):
            self.sw, self.slot_z = {}, {}
        for slot, (parent, val) in defaults.items():
            self.slot_parent[slot] = parent
            self.slot_z[slot] = _c._state["z"]
            sw = switch(val)
            g = group(parent, name=f"{slot}_{val}")
            self.build_option(slot, val, g)
            sw.add(val, g)
            self.sw[slot] = sw
            _c._state["z"] = max(_c._state["z"], self.slot_z[slot] + self.BAND)


# ============================================================== DOG
class Dog(Character):
    """White floppy-eared dog with red collar.
    eyes:  dot | wide | closed | squint | angry | side | dead | spiral | stars
    brows: soft | none | angry | worried | raised | smug
    mouth: smile | w | open | o | flat | frown | grin | shout | teeth
    arms:  chest | hip | point | up | hold | shrug | wave | none | present | thumb
    """

    def __init__(self, parent=None, x=960, y=900, s=0.5, flip=False, color=WHITE, ink=INK, collar=COLLAR,
                 eyes="dot", brows="soft", mouth="smile", arms="chest", legs="stand", tail=True):
        self.col, self.ink, self.collar = color, ink, collar
        self.slot_parent = {}
        self.root = group(parent, x, y, s=(-s if flip else s, s), name="dog")
        o = group(self.root, -385, -945, name="dog_off")   # local design space (crop coords)
        self.o = o
        LW = 26
        self.LW = LW
        # tail (behind everything)
        self.tail = group(o, 575, 760, name="tail")
        if tail:
            shape(smooth([(-15, 25), (70, -50), (115, -130), (118, -205), (145, -212), (172, -120), (135, -10), (30, 45)]),
                  color, ink, LW, self.tail)
        # body
        self.body = group(o, name="body")
        shape(poly([(245, 470), (540, 465), (578, 790), (212, 790)]), color, None, 0, self.body)
        self.legs_parent = self.body
        self._init_slots({"legs": (self.body, legs)})
        stroke(line((212, 790), (578, 785)), ink, LW, self.body)
        # head
        self.head = group(o, 390, 470, name="head")      # pivot at neck
        h = group(self.head, -390, -470)
        self.h = h
        shape(smooth([(208, 95), (140, 110), (78, 185), (45, 300), (68, 420), (140, 482), (200, 470),
                      (192, 300)]), color, ink, LW, h)                              # left ear
        shape(smooth([(158, 300), (172, 170), (250, 78), (390, 36), (525, 66), (603, 150), (628, 282),
                      (602, 402), (522, 460), (390, 480), (258, 462), (186, 400)]), color, ink, LW, h)
        self.face = group(h, name="face")
        self._init_slots({"eyes": (self.face, eyes), "brows": (self.face, brows), "mouth": (self.face, mouth)})
        # nose
        shape(smooth([(298, 298), (330, 286), (364, 298), (354, 322), (330, 331), (306, 322)]), ink, None, 0, self.face)
        self.rear = group(h, name="right_ear")
        shape(smooth([(515, 160, "k"), (565, 104), (645, 120), (718, 222), (746, 342), (712, 452), (622, 488),
                      (572, 452), (540, 320)]), color, ink, LW, self.rear)
        # collar
        stroke(smooth([(224, 470), (390, 484), (560, 464)], closed=False), collar, 36, o, caps=True)
        # arms
        self.arms_parent = o
        self._init_slots({"arms": (o, arms)})

    # ------------------------------------------------------------ options
    def build_option(self, slot, val, g):
        ink, LW, col = self.ink, self.LW, self.col
        if slot == "legs":
            if val == "stand":
                stroke(smooth([(245, 470), (230, 700), (213, 940)], closed=False), ink, LW, g)
                stroke(smooth([(530, 468), (555, 700), (572, 942)], closed=False), ink, LW, g)
                stroke(line((213, 940), (168, 944)), ink, LW, g)
                stroke(line((572, 942), (536, 946)), ink, LW, g)
            elif val == "wide":       # power stance
                stroke(smooth([(245, 470), (225, 700), (190, 800), (150, 940)], closed=False), ink, LW, g)
                stroke(smooth([(530, 468), (560, 700), (600, 800), (640, 935)], closed=False), ink, LW, g)
                stroke(line((150, 940), (105, 944)), ink, LW, g)
                stroke(line((640, 935), (690, 940)), ink, LW, g)
            elif val == "walk":
                stroke(smooth([(245, 470), (228, 700), (180, 935)], closed=False), ink, LW, g)
                stroke(smooth([(530, 468), (556, 700), (610, 930)], closed=False), ink, LW, g)
                stroke(line((180, 935), (135, 940)), ink, LW, g)
                stroke(line((610, 930), (575, 938)), ink, LW, g)
            elif val == "none":
                stroke(line((245, 470), (215, 790)), ink, LW, g)
                stroke(line((530, 468), (575, 790)), ink, LW, g)
        elif slot == "eyes":
            L, R = (222, 262), (476, 268)
            if val == "dot":
                for c in (L, R):
                    shape(circle(*c, 19), ink, None, 0, g)
            elif val == "wide":
                for c in (L, R):
                    shape(circle(c[0], c[1] - 4, 44), WHITE, ink, 11, g)
                    shape(circle(c[0] + 6, c[1] + 2, 9), ink, None, 0, g)
            elif val == "closed":
                for c in (L, R):
                    stroke(smooth([(c[0] - 24, c[1] + 6), (c[0], c[1] - 12), (c[0] + 24, c[1] + 6)], closed=False), ink, 12, g)
            elif val == "squint":
                for c in (L, R):
                    stroke(line((c[0] - 24, c[1]), (c[0] + 24, c[1])), ink, 12, g)
            elif val == "angry":
                for c in (L, R):
                    shape(circle(c[0], c[1] + 4, 17), ink, None, 0, g)
            elif val == "side":
                for c in (L, R):
                    shape(circle(c[0] - 12, c[1], 18), ink, None, 0, g)
            elif val == "dead":
                for c in (L, R):
                    stroke(line((c[0] - 20, c[1] - 20), (c[0] + 20, c[1] + 20)), ink, 11, g)
                    stroke(line((c[0] + 20, c[1] - 20), (c[0] - 20, c[1] + 20)), ink, 11, g)
            elif val == "spiral":
                for c in (L, R):
                    pts = [(c[0] + math.cos(a / 4) * a * 1.6, c[1] + math.sin(a / 4) * a * 1.6) for a in range(0, 26)]
                    stroke(smooth(pts, closed=False), ink, 7, g)
            elif val == "half":
                for c in (L, R):
                    shape(path(f"M{c[0]-20},{c[1]} A20,20 0 0 0 {c[0]+20},{c[1]} Z"), ink, None, 0, g)
                    stroke(line((c[0] - 26, c[1] - 2), (c[0] + 26, c[1] - 2)), ink, 9, g)
        elif slot == "brows":
            if val == "soft":
                stroke(smooth([(214, 162), (232, 148), (252, 160)], closed=False), ink, 10, g)
                stroke(smooth([(456, 206), (474, 193), (494, 205)], closed=False), ink, 10, g)
            elif val == "angry":
                stroke(line((190, 200), (262, 228)), ink, 13, g)
                stroke(line((512, 230), (440, 252)), ink, 13, g)
            elif val == "worried":
                stroke(line((188, 222), (250, 196)), ink, 11, g)
                stroke(line((446, 212), (506, 236)), ink, 11, g)
            elif val == "raised":
                stroke(smooth([(196, 172), (224, 150), (254, 166)], closed=False), ink, 11, g)
                stroke(smooth([(450, 180), (478, 160), (508, 176)], closed=False), ink, 11, g)
            elif val == "smug":
                stroke(line((196, 206), (258, 224)), ink, 12, g)
                stroke(smooth([(452, 196), (478, 186), (504, 196)], closed=False), ink, 11, g)
        elif slot == "mouth":
            cx = 330
            if val in ("smile", "w"):
                if val == "smile":
                    shape(smooth([(305, 356), (356, 356), (352, 380), (330, 390), (309, 380)]), TONGUE, ink, 8, g)
                stroke(line((cx, 330), (cx, 346)), ink, 10, g)
                stroke(smooth([(270, 350), (298, 362), (330, 346)], closed=False), ink, 10, g)
                stroke(smooth([(330, 346), (362, 362), (392, 350)], closed=False), ink, 10, g)
            elif val == "open":
                shape(smooth([(282, 350), (378, 350), (366, 400), (330, 418), (294, 400)]), "#7a1f2b", ink, 9, g)
                shape(smooth([(304, 392), (356, 392), (346, 412), (330, 418), (314, 412)]), TONGUE, None, 0, g)
                stroke(line((cx, 330), (cx, 350)), ink, 10, g)
            elif val == "grin":
                shape(smooth([(270, 346, "k"), (392, 346, "k"), (370, 392), (330, 404), (290, 392)]), "#7a1f2b", ink, 9, g)
                shape(smooth([(306, 384), (354, 384), (344, 400), (330, 404), (316, 400)]), TONGUE, None, 0, g)
                stroke(line((cx, 330), (cx, 346)), ink, 10, g)
            elif val == "o":
                shape(ellipse(cx, 372, 16, 20), "#7a1f2b", ink, 9, g)
                stroke(line((cx, 330), (cx, 350)), ink, 10, g)
            elif val == "flat":
                stroke(line((cx, 330), (cx, 352)), ink, 10, g)
                stroke(line((292, 356), (368, 356)), ink, 10, g)
            elif val == "frown":
                stroke(line((cx, 330), (cx, 348)), ink, 10, g)
                stroke(smooth([(286, 378), (330, 352), (374, 378)], closed=False), ink, 10, g)
            elif val == "shout":
                shape(smooth([(270, 350), (390, 350), (380, 440), (330, 470), (280, 440)]), "#7a1f2b", ink, 9, g)
                shape(smooth([(300, 430), (360, 430), (350, 458), (330, 468), (310, 458)]), TONGUE, None, 0, g)
            elif val == "teeth":
                shape(rrect(280, 346, 100, 40, 14), WHITE, ink, 9, g)
                stroke(line((330, 346), (330, 386)), ink, 6, g)
                stroke(line((280, 366), (380, 366)), ink, 6, g)
        elif slot == "arms":
            paw_l = [(262, 616), (268, 584), (288, 574), (302, 600), (316, 580), (334, 590), (338, 614)]
            paw_r = [(418, 614), (424, 582), (444, 572), (458, 598), (472, 578), (490, 588), (494, 614)]
            if val == "chest":
                stroke(smooth(paw_l, closed=False), ink, LW, g)
                stroke(smooth(paw_r, closed=False), ink, LW, g)
            elif val == "hip":
                stroke(smooth([(243, 520), (172, 600), (232, 690)], closed=False), ink, LW, g)
                stroke(smooth(paw_r, closed=False), ink, LW, g)
            elif val == "point":        # left arm straight out to the left
                stroke(smooth([(243, 540), (150, 545), (40, 530)], closed=False), ink, LW, g)
                stroke(smooth([(40, 530), (20, 515), (22, 495)], closed=False), ink, LW - 4, g)
                stroke(smooth(paw_r, closed=False), ink, LW, g)
            elif val == "lift":         # big loop up beside the head, hand at ~(95,150)
                stroke(smooth([(243, 520), (-40, 540), (-130, 330), (-40, 120)], closed=False), ink, LW, g)
                stroke(smooth(paw_r, closed=False), ink, LW, g)
            elif val == "up":           # left arm raised (holding something up)
                stroke(smooth([(243, 520), (160, 430), (130, 300)], closed=False), ink, LW, g)
                stroke(smooth(paw_r, closed=False), ink, LW, g)
            elif val == "hold":         # both arms forward/left, holding an object at ~(90,560)
                stroke(smooth([(243, 540), (170, 590), (100, 580)], closed=False), ink, LW, g)
                stroke(smooth([(520, 560), (330, 640), (140, 610)], closed=False), ink, LW, g)
            elif val == "present":      # left arm out, palm up
                stroke(smooth([(243, 540), (150, 600), (60, 590)], closed=False), ink, LW, g)
                stroke(smooth([(60, 590), (40, 575), (50, 555)], closed=False), ink, LW - 4, g)
                stroke(smooth(paw_r, closed=False), ink, LW, g)
            elif val == "shrug":
                stroke(smooth([(243, 530), (150, 600), (80, 540)], closed=False), ink, LW, g)
                stroke(smooth([(535, 530), (630, 600), (700, 540)], closed=False), ink, LW, g)
            elif val == "wave":
                stroke(smooth(paw_l, closed=False), ink, LW, g)
                stroke(smooth([(535, 520), (640, 470), (700, 360)], closed=False), ink, LW, g)
            elif val == "thumb":
                stroke(smooth([(243, 540), (150, 545), (80, 520)], closed=False), ink, LW, g)
                stroke(line((80, 520), (78, 470)), ink, LW - 4, g)
                stroke(smooth(paw_r, closed=False), ink, LW, g)
            elif val == "fists":        # fighting pose, both fists up
                stroke(smooth([(243, 540), (180, 600), (230, 520)], closed=False), ink, LW, g)
                shape(circle(232, 512, 24), WHITE, ink, LW - 6, g)
                stroke(smooth([(535, 540), (600, 600), (548, 520)], closed=False), ink, LW, g)
                shape(circle(548, 512, 24), WHITE, ink, LW - 6, g)
            # 'none' -> nothing

    def hold_point(self):
        """local design coords where 'hold'/'up'/'present' hands are (for attaching props)"""
        return {"hold": (100, 580), "up": (130, 290), "present": (60, 585), "point": (30, 520)}


# ============================================================== STICKMAN
class Stickman(Character):
    """Round-headed stick person ("you").  ~400 local px tall at s=1, origin at feet.
    eyes:  dot | wide | worried | closed | spiral | dead | angry | squint | tiny
    mouth: flat | smile | open | frown | wobble | o | grit | grin | none
    arms:  down | up | sword | out | flail | cross | wave | hold
    legs:  stand | wide | run | float | sit | kneel
    """

    def __init__(self, parent=None, x=960, y=900, s=1.0, flip=False, eyes="dot", mouth="flat", arms="down",
                 legs="stand", brows="none", ink=INK, sweat=False):
        self.ink = ink
        self.slot_parent = {}
        self.root = group(parent, x, y, s=(-s if flip else s, s), name="stick")
        o = group(self.root, 0, 0)
        self.o = o
        self.LW = 10
        self.legs = group(o)
        self._init_slots({"legs": (self.legs, legs)})
        self.body = group(o, 0, -95)
        shape(smooth([(-50, -150), (50, -150), (48, -20, "k"), (40, 0, "k"), (-40, 0, "k"), (-48, -20, "k")]),
              WHITE, ink, self.LW, self.body)
        stroke(smooth([(2, -120), (-5, -100), (4, -80), (-4, -60), (3, -40)], closed=False), ink, 5, self.body)
        self.arms = group(o, 0, -95)
        self._init_slots({"arms": (self.arms, arms)})
        self.head = group(o, 0, -230)
        shape(circle(0, -78, 82), WHITE, ink, self.LW + 1, self.head)
        self.face = group(self.head, 0, -78)
        self._init_slots({"eyes": (self.face, eyes), "mouth": (self.face, mouth), "brows": (self.face, brows)})

    def build_option(self, slot, val, g):
        ink, LW = self.ink, self.LW
        if slot == "legs":
            if val == "stand":
                stroke(smooth([(-28, -100), (-32, -40), (-30, 0)], closed=False), ink, LW, g)
                stroke(smooth([(28, -100), (32, -40), (30, 0)], closed=False), ink, LW, g)
            elif val == "wide":
                stroke(smooth([(-28, -100), (-52, -50), (-66, 0)], closed=False), ink, LW, g)
                stroke(smooth([(28, -100), (52, -50), (66, 0)], closed=False), ink, LW, g)
                stroke(line((-66, 0), (-84, 2)), ink, LW, g)
                stroke(line((66, 0), (84, 2)), ink, LW, g)
            elif val == "crouch":
                stroke(smooth([(-28, -100), (-70, -60), (-62, 0)], closed=False), ink, LW, g)
                stroke(smooth([(28, -100), (70, -60), (62, 0)], closed=False), ink, LW, g)
                stroke(line((-62, 0), (-80, 0)), ink, LW, g)
                stroke(line((62, 0), (80, 0)), ink, LW, g)
            elif val == "run":
                stroke(smooth([(-28, -100), (-70, -50), (-100, -20)], closed=False), ink, LW, g)
                stroke(smooth([(28, -100), (50, -40), (35, 0)], closed=False), ink, LW, g)
            elif val == "float":
                stroke(smooth([(-28, -100), (-50, -55), (-72, -20)], closed=False), ink, LW, g)
                stroke(smooth([(28, -100), (40, -50), (30, -5)], closed=False), ink, LW, g)
            elif val == "sit":
                stroke(smooth([(-28, -100), (-70, -95), (-80, -40)], closed=False), ink, LW, g)
                stroke(smooth([(28, -100), (70, -95), (80, -40)], closed=False), ink, LW, g)
        elif slot == "arms":
            if val == "down":
                stroke(line((-46, -138), (-80, -30)), ink, LW, g)
                stroke(line((46, -138), (80, -30)), ink, LW, g)
            elif val == "scared":
                stroke(smooth([(-48, -130), (-95, -110), (-105, -70)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (95, -110), (105, -70)], closed=False), ink, LW, g)
            elif val == "up":
                stroke(smooth([(-48, -135), (-80, -190), (-90, -250)], closed=False), ink, LW, g)
                stroke(smooth([(48, -135), (80, -190), (90, -250)], closed=False), ink, LW, g)
            elif val == "out":
                stroke(smooth([(-48, -130), (-110, -130), (-160, -120)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (110, -130), (160, -120)], closed=False), ink, LW, g)
            elif val == "flail":
                stroke(smooth([(-48, -130), (-100, -170), (-130, -150)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (100, -100), (140, -110)], closed=False), ink, LW, g)
            elif val == "fight":          # sword in right hand (screen right), shield on left arm
                stroke(smooth([(-48, -130), (-70, -95), (-55, -70)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (80, -90), (110, -75)], closed=False), ink, LW, g)
            elif val == "hold":
                stroke(smooth([(-48, -130), (-30, -80), (20, -80)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (60, -80), (40, -76)], closed=False), ink, LW, g)
            elif val == "wave":
                stroke(smooth([(-48, -130), (-72, -80), (-78, -30)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (100, -170), (110, -240)], closed=False), ink, LW, g)
            elif val == "reach":         # right arm stretched up/right (reaching for the roll)
                stroke(line((-46, -138), (-80, -30)), ink, LW, g)
                stroke(smooth([(48, -130), (125, -150), (200, -178)], closed=False), ink, LW, g)
            elif val == "face":          # hands on cheeks (scream)
                stroke(smooth([(-48, -130), (-104, -150), (-74, -196)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (104, -150), (74, -196)], closed=False), ink, LW, g)
            elif val == "point":
                stroke(line((-46, -138), (-80, -30)), ink, LW, g)
                stroke(smooth([(48, -130), (120, -132), (190, -136)], closed=False), ink, LW, g)
            elif val == "hips":
                stroke(smooth([(-48, -130), (-96, -86), (-44, -50)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (96, -86), (44, -50)], closed=False), ink, LW, g)
            elif val == "holdup":        # both hands above the head holding something
                stroke(smooth([(-48, -135), (-70, -210), (-40, -290)], closed=False), ink, LW, g)
                stroke(smooth([(48, -135), (70, -210), (40, -290)], closed=False), ink, LW, g)
            elif val == "cross":
                stroke(smooth([(-48, -130), (-30, -90), (50, -100)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (30, -96), (-50, -108)], closed=False), ink, LW, g)
            elif val == "shrug":
                stroke(smooth([(-48, -130), (-100, -96), (-130, -150)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (100, -96), (130, -150)], closed=False), ink, LW, g)
            elif val == "shiver":        # arms hugging the body
                stroke(smooth([(-48, -130), (-70, -80), (30, -110)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (70, -84), (-30, -116)], closed=False), ink, LW, g)
            elif val == "pray":
                stroke(smooth([(-48, -130), (-60, -90), (-4, -140)], closed=False), ink, LW, g)
                stroke(smooth([(48, -130), (60, -90), (4, -140)], closed=False), ink, LW, g)
        elif slot == "eyes":
            L, R = (-34, -8), (34, -8)
            if val == "dot":
                for c in (L, R):
                    shape(circle(*c, 7), ink, None, 0, g)
            elif val == "smug":
                for c in (L, R):
                    shape(path(f"M{c[0]-9},{c[1]-2} A9,9 0 0 0 {c[0]+9},{c[1]-2} Z"), ink, None, 0, g)
                    stroke(line((c[0] - 14, c[1] - 4), (c[0] + 14, c[1] - 4)), ink, 5, g)
            elif val == "tiny":
                for c in (L, R):
                    shape(circle(*c, 4.5), ink, None, 0, g)
            elif val in ("wide", "worried"):
                for c in (L, R):
                    shape(circle(c[0], c[1], 20), WHITE, ink, 6, g)
                    shape(circle(c[0], c[1] + 2, 5), ink, None, 0, g)
                if val == "worried":
                    stroke(line((-52, -42), (-20, -52)), ink, 6, g)
                    stroke(line((52, -42), (20, -52)), ink, 6, g)
            elif val == "closed":
                for c in (L, R):
                    stroke(smooth([(c[0] - 14, c[1] + 4), (c[0], c[1] - 6), (c[0] + 14, c[1] + 4)], closed=False), ink, 6, g)
            elif val == "squint":
                for c in (L, R):
                    stroke(line((c[0] - 14, c[1]), (c[0] + 14, c[1])), ink, 6, g)
            elif val == "spiral":
                for c in (L, R):
                    pts = [(c[0] + math.cos(a / 3.2) * a * 0.9, c[1] + math.sin(a / 3.2) * a * 0.9) for a in range(0, 24)]
                    stroke(smooth(pts, closed=False), ink, 4.5, g)
            elif val == "dead":
                for c in (L, R):
                    stroke(line((c[0] - 12, c[1] - 12), (c[0] + 12, c[1] + 12)), ink, 6, g)
                    stroke(line((c[0] + 12, c[1] - 12), (c[0] - 12, c[1] + 12)), ink, 6, g)
            elif val == "angry":
                for c in (L, R):
                    shape(circle(c[0], c[1], 17), WHITE, ink, 6, g)
                    shape(circle(c[0] + (5 if c[0] < 0 else -5), c[1] + 2, 6), ink, None, 0, g)
                stroke(line((-58, -40), (-18, -26)), ink, 7, g)
                stroke(line((58, -40), (18, -26)), ink, 7, g)
            elif val == "side":
                for c in (L, R):
                    shape(circle(c[0] + 10, c[1], 7), ink, None, 0, g)
        elif slot == "mouth":
            if val == "flat":
                stroke(line((-12, 30), (14, 30)), ink, 6, g)
            elif val == "smile":
                stroke(smooth([(-18, 26), (0, 36), (18, 26)], closed=False), ink, 6, g)
            elif val == "grin":
                shape(path("M-26,22 L26,22 A26,26 0 0 1 -26,22 Z"), "#7a1f2b", ink, 5, g)
            elif val == "open":
                shape(ellipse(0, 34, 14, 12), "#7a1f2b", ink, 5, g)
            elif val == "o":
                shape(ellipse(0, 34, 8, 10), WHITE, ink, 5, g)
            elif val == "frown":
                stroke(smooth([(-18, 38), (0, 28), (18, 38)], closed=False), ink, 6, g)
            elif val == "wobble":
                stroke(smooth([(-22, 36), (-11, 28), (0, 36), (11, 28), (22, 36)], closed=False), ink, 5, g)
            elif val == "grit":
                shape(rrect(-24, 22, 48, 20, 6), WHITE, ink, 5, g)
                stroke(line((-8, 22), (-8, 42)), ink, 3, g)
                stroke(line((8, 22), (8, 42)), ink, 3, g)
            elif val == "scream":
                shape(smooth([(-20, 22), (20, 22), (16, 52), (0, 60), (-16, 52)]), "#7a1f2b", ink, 5, g)
        elif slot == "brows":
            if val == "worried":
                stroke(line((-52, -40), (-20, -50)), ink, 6, g)
                stroke(line((52, -40), (20, -50)), ink, 6, g)
            elif val == "angry":
                stroke(line((-56, -44), (-18, -30)), ink, 7, g)
                stroke(line((56, -44), (18, -30)), ink, 7, g)
