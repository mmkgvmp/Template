WIN_WIDTH, WIN_HEIGHT = 600, 600

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

from random import *

keysPressed = set()
keysReleased = set()
keysDown = set()

from Utils.modules import graphics
from Utils.modules import keyboard
from Utils.classes.StateMachine import StateMachine
from Utils.classes.Texture import Texture

from Utils.classes.BaseState import BaseState

from States.PikaState import PikaState
from States.DVDState import DVDState 

from Classes.Player import Player
