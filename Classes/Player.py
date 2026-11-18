from Utils.modules import graphics
from Dependencies import *
import random

class Player:
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.velocity = 5

    def update(self):
        if keyboard.isDown('w'):
            self.y -= self.velocity
        if keyboard.isDown('s'):
            self.y += self.velocity
            
        if keyboard.isDown('d'):
            self.x += self.velocity
        if keyboard.isDown('a'):
            self.x -= self.velocity
    
    def render(self):
        graphics.rectangle(self.x, self.y, self.width, self.height)