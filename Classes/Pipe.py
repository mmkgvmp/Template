from Dependencies import *

class Pipe:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.sprite = Texture("Graphics/green-pipes/green-pipes.png")
        
        self.width = self.sprite.width
        self.height = self.sprite.height
        
    def render(self, flip):
        y = self.y if flip == 1 else -self.y-self.height
        graphics.draw(self.sprite, self.x, y, 0, 1, flip)