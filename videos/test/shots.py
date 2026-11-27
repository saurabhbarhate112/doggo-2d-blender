from doggo.core import *
from doggo.chars import Dog, Stickman
from doggo.creatures import *
from doggo import bgs

def t_ruins():
    bgs.ruins_underwater()
    MantisFront(x=1500, y=990, s=0.75)
    Stickman(x=500, y=1000, s=1.2, eyes="wide", mouth="flat")

def t_burrow():
    bgs.burrow_dark()
    MantisSide(x=500, y=900, s=0.7)
    ClubArm(x=1500, y=300, length=400)

def t_close():
    bgs.white()
    MantisFaceClose(x=960, y=600, s=0.9)

def t_eyes():
    bgs.ruins_underwater()
    MantisEyesBig(x=960, y=1100, s=1.0)

def t_top():
    bgs.sand_topdown()
    MantisTop(x=1200, y=540, s=1.2)

SHOTS = [(0, 1, t_ruins), (1, 2, t_burrow), (2, 3, t_close), (3, 4, t_eyes), (4, 5, t_top)]
