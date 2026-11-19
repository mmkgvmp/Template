from Utils.modules import graphics
from Dependencies import *
import random

class Player:
    def __init__(self, x, y, width, height, number):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.velocity = 1
        self.number = number

    def update(self):
        if self.number == 1:
            self.move1()
        elif self.number == 2:
            self.move2()
    
    def move1(self):
        if keyboard.isDown('w'):
            self.y -= self.velocity
        if keyboard.isDown('s'):
            self.y += self.velocity
            
        if keyboard.isDown('d'):
            self.x += self.velocity
        if keyboard.isDown('a'):
            self.x -= self.velocity
            
    def move2(self):
        if keyboard.isDown(GLUT_KEY_UP):
            self.y -= self.velocity
        if keyboard.isDown(GLUT_KEY_DOWN):
            self.y += self.velocity
            
        if keyboard.isDown(GLUT_KEY_LEFT):
            self.x -= self.velocity
        if keyboard.isDown(GLUT_KEY_RIGHT):
            self.x += self.velocity
            
    def render(self):
        graphics.rectangle(self.x, self.y, self.width, self.height)