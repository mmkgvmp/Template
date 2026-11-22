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

GRAVITY = 0.125

from Utils.modules.z_modules import *
from Utils.classes.z_classes import *

textures = None

from Classes.Bird import Bird
from Classes.Pipe import Pipe
from Classes.PipePair import PipePair

from States.PlayState import PlayState
from States.StartState import StartState
from States.GetReadyState import GetReadyState
from States.GameOverState import GameOverState

def initTextures():
    return {
        'ground' :          Texture("Graphics/ground.png"),
        'background' :      Texture("Graphics/background/background.png"),
        'numbers':
            [
                Texture('Graphics/numbers/0.png'),
                Texture('Graphics/numbers/1.png'),
                Texture('Graphics/numbers/2.png'),
                Texture('Graphics/numbers/3.png'),
                Texture('Graphics/numbers/4.png'),
                Texture('Graphics/numbers/5.png'),
                Texture('Graphics/numbers/6.png'),
                Texture('Graphics/numbers/7.png'),
                Texture('Graphics/numbers/8.png'),
                Texture('Graphics/numbers/9.png')
            ]
    }