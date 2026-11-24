from Dependencies import *

class Bird:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        
        self.r = 0
        
        self.jumpVelocity = -2.3
        self.vy = 0
        
        self.color = color
        self.sprites = []
        self.score = 0
        
        for i in range(3):
            self.sprites.insert(i+1, Texture(f'Graphics/flappy-{color}/flappy-{color}_{i+1}.png'))
            
        self.currentSprite = self.sprites[0]
        
        self.width = self.currentSprite.width
        self.height = self.currentSprite.height
        
    def update(self, dt):
        self.vy = min(self.vy+GRAVITY, 5)
        self.y += self.vy

        if keyboard.wasPressed(' '): self.vy = self.jumpVelocity

    
    def render(self):
        graphics.draw(self.currentSprite, self.x, math.floor(self.y+0.5), self.r)