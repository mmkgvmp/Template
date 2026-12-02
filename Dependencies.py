import math
from random import * 
from operator import *

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

SCALE = 3

VIR_WIDTH, VIR_HEIGHT = 288, 256 
WIN_WIDTH, WIN_HEIGHT = VIR_WIDTH*SCALE, VIR_HEIGHT*SCALE

keysPressed = set()
keysReleased = set()
keysDown = set()

mousePressed = set()
mouseReleased = set()

GRAVITY = 0.125

from Utils.modules.tween import *

Globals = {
    'scroll': True, 'mouse': None,
    'p1' : 'f', 'p2' : 'k',
    'transition_alpha' : 0
}

Flux = TweenManager()

GROUND_VELOCITY = 1.0
groundX = 0

BACKGROUND_VELOCITY = 0.5
BackgroundX = 0

from Utils.classes.Texture import Texture
from Utils.classes.Animation import Animation
import Utils.modules.graphics as graphics

from Utils.classes.BaseState import BaseState

import Utils.modules.mouse as mouse
from Utils.classes.Button import Button

from Utils.classes.Canvas import Canvas
from Utils.classes.StateMachine import StateMachine

import Utils.modules.keyboard as keyboard
import Utils.modules.physics as physics

from assets import TEXTURES

from Classes.Pipe import Pipe
from Classes.PipePair import PipePair
from Classes.Bird import Bird

from States.StartState import StartState
from States.GetReadyState import GetReadyState
from States.PlayState import PlayState
from States.Play2ScoreState import Play2ScoreState 
from States.ScoreState import ScoreState