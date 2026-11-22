from Dependencies import *

class PipePair:
    def __init__(self, x, y):
        self.sprite = Texture("Graphics/green-pipes/green-pipes.png")
        self.x = x
        self.y = y
        self.gap = 50
        
        self.width = self.sprite.width
        self.height = self.sprite.height

        self.counted = False
        self.vx = 1
        
        self.pipes = {
            'bottom' : Pipe(self.x, self.y),
            'upper' : Pipe(self.x, self.y-self.height-self.gap)
        }
        
    def update(self, dt): 
        self.x -= self.vx
        for _, pipe in self.pipes.items():
            pipe.x = self.x
    
    def reset(self):
        y = randint(80, VIR_HEIGHT-86)
        self.pipes['bottom'].y = y
        self.pipes['upper'].y = y-self.height-self.gap
        self.counted = False
    
    def render(self): 
        self.pipes['bottom'].render(1)
        self.pipes['upper'].render(-1)