from Dependencies import *

class Bird:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        
        self.jumpVelocity = -4.415
        self.vy = 0
        
        self.color = color
        self.sprites = []
        
        for i in range(3):
            self.sprites.insert(i+1, Texture(f'Graphics/flappy-{color}/flappy-{color}_{i+1}.png'))
            
        self.currentSprite = self.sprites[0]
        
    def update(self, dt):
        print(self.vy)
        self.vy = min(self.vy+GRAVITY, 9.598)
        self.y += self.vy

        if keyboard.wasPressed('\x20'): self.vy = self.jumpVelocity

    
    def render(self):
        graphics.draw(self.currentSprite, self.x, math.floor(self.y+0.5))