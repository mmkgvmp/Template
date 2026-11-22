import math
from random import * 

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

SCALE = 3

VIR_WIDTH, VIR_HEIGHT = 144, 256 
WIN_WIDTH, WIN_HEIGHT = VIR_WIDTH*SCALE, VIR_HEIGHT*SCALE

keysPressed = set()
keysReleased = set()
keysDown = set()

GRAVITY = 0.125

GROUND_VELOCITY = 1
groundX = 0
groundScroll = False

BACKGROUND_VELOCITY = 0.5
BackgroundX = 0
backgroundScroll = False

textures = None

from Utils.classes.BaseState import BaseState
from Utils.classes.Texture import Texture
from Utils.classes.Canvas import Canvas
from Utils.classes.StateMachine import StateMachine

import Utils.modules.keyboard as keyboard
import Utils.modules.physics as physics
import Utils.modules.graphics as graphics

from Classes.Bird import Bird
from Classes.Pipe import Pipe
from Classes.PipePair import PipePair

from States.PlayState import PlayState
from States.StartState import StartState
from States.GetReadyState import GetReadyState
from States.GameOverState import GameOverState 

from assets import TEXTURES