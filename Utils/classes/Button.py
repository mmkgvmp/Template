from Dependencies import *

class Button:
    def __init__(self, x, y, texture):
        self.x = x
        self.y = y
        
        self.pressed = False
        
        self.texture = texture
        self.width = self.texture.width
        self.height = self.texture.height
        
    def _x_axis_check(self):
        return self.x + self.width >= Globals['mouse'][0] >= self.x
    
    def _y_axis_check(self):
        return self.y + self.height >= Globals['mouse'][1] >= self.y
    
    def update(self, dt):
        if mouse.wasReleased(0):
            self.pressed = False
        
        if mouse.wasPressed(0):
            if self._x_axis_check() and self._y_axis_check(): 
                self.pressed = True
        
    def isPressed(self): return mouse.wasReleased(0) and self.pressed
    
    def render(self):
        y = self.y if not self.pressed else self.y+3
        graphics.draw(self.texture, self.x, y)