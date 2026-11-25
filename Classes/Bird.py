from Dependencies import *

class Bird:
    def __init__(self, x, y, color, actionKey):
        self.x = x
        self.y = y
        self.id = str(id(self))
        
        self.actionKey = actionKey
        
        self.isDead = False
        
        self.r = 0
        
        self.jumpVelocity = -2.3
        self.vy = 0
        self.vx = 1
        
        self.color = color
        self.sprites = []
        self.score = 0
        
        for i in range(3):
            self.sprites.insert(i+1, Texture(f'Graphics/flappy-{color}/flappy-{color}_{i+1}.png'))
            
        self.currentSprite = self.sprites[0]
        
        self.width = self.currentSprite.width
        self.height = self.currentSprite.height
        
    def update(self, dt, pipePairs : list[PipePair] = None):
        self.vy = min(self.vy+GRAVITY, 5)
        self.y += self.vy
  
        if not self.isDead:
            if keyboard.wasPressed(self.actionKey):
                self.vy = self.jumpVelocity
                
            for pipePair in pipePairs:
                pipePair.counted.setdefault(self.id, False)
                    
                if self.x > pipePair.x + pipePair.width and not pipePair.counted[self.id]: 
                    self.score += 1
                    pipePair.counted[self.id] = True
                                        
                for _, pipe in pipePair.pipes.items():
                    if physics.AABBCollision(self, pipe): self.isDead = True
        
            if self.y < 0 or self.y+self.height > VIR_HEIGHT-56: 
                self.isDead = True
        else:
            if Globals['scroll']: self.x -= self.vx
            
            if self.y+self.height > VIR_HEIGHT-56: 
                self.vy = 0
                self.y = VIR_HEIGHT-56 - self.height
        
    def render(self):
        graphics.draw(self.currentSprite, self.x, math.floor(self.y+0.5), self.r)
        if not self.isDead:
            graphics.drawNumber(self.score, TEXTURES['numbers-small'], 
                                self.x+self.width, math.floor(self.y-5
                                                              
                                                              +0.5))