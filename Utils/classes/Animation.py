import Utils.modules.graphics as graphics

class Animation: 
    def __init__(self, frames: list, duration = 0):
        self.frames = frames
        self.duration = duration/1000
        self.speed = 1
        self.current = self.frames[0]
        self.type = type
        
        self.noFrame = 0
        self.timer = 0
        
        self._ping = False
        
    def update(self, dt):
        self.timer += dt*self.speed
        
        if self.timer >= self.duration:
            if not self._ping:
                self.noFrame += 1
            elif self._ping:
                self.noFrame -= 1    
            
            self.current = self.frames[self.noFrame]
            self.timer = 0
            
            if self.noFrame == len(self.frames) - 1:
                self._ping = True
            elif self.noFrame == 0:
                self._ping = False
            
    def draw(self, x, y, r): 
        graphics.draw(self.current, x, y, r)