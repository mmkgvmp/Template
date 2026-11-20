SCALE = 3

VIR_WIDTH, VIR_HEIGHT = 144, 256 
WIN_WIDTH, WIN_HEIGHT = VIR_WIDTH*SCALE, VIR_HEIGHT*SCALE

import math

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

from random import *

keysPressed = set()
keysReleased = set()
keysDown = set()

from Utils.modules import graphics, keyboard, physics

from Utils.classes.Texture import Texture
from Utils.classes.StateMachine import StateMachine

from Utils.classes.BaseState import BaseState
from States.PlayState import PlayState

