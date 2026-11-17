WIN_WIDTH, WIN_HEIGHT = 600, 600

from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

from random import *

keysPressed = set()
keysReleased = set()
keysDown = set()

from Utils import graphics
from Utils import keyboard
from Utils.StateMachine import StateMachine
from Utils.Texture import Texture

from Utils.BaseState import BaseState

from States.PikaState import PikaState
from States.DVDState import DVDState 

from Classes.Player import Player
