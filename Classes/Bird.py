from Dependencies import *

class Bird:
    def __init__(self, x, y, color, actionKey):
        self.initX = x
        self.initY = y
        
        self.x = x
        self.y = y
        self.id = str(id(self))
        
        self.actionKey = actionKey
        
        self.state = 'controllable' 
        
        self.r = 0
        
        self.jumpVelocity = -2.3
        self.vy = 0
        self.vx = 1
        self.maxFallVelocity = 5
        
        self.color = color
        self.sprites = []
        self.score = 0
        
        for i in range(3):
            self.sprites.insert(i+1, Texture(f'Graphics/flappy-{color}/flappy-{color}_{i+1}.png'))
            
        self.currentSprite = self.sprites[0]
        
        self.width = self.currentSprite.width
        self.height = self.currentSprite.height
        
    def update(self, dt, pipePairs : list[PipePair] = None):
        self.vy = min(self.vy+GRAVITY, self.maxFallVelocity)
        self.y += self.vy
        self.r = math.floor(self.vy/self.maxFallVelocity*90) 

        if self.state == 'controllable':
            if keyboard.wasPressed(self.actionKey):
                self.jump()
                                
            for pipePair in pipePairs:
                pipePair.counted.setdefault(self.id, False)
                    
                if self.x > pipePair.x + pipePair.width and not pipePair.counted[self.id]: 
                    self.score += 1
                    pipePair.counted[self.id] = True
                                        
                for _, pipe in pipePair.pipes.items():
                    if physics.AABBCollision(self, pipe): self.state = 'dead'
        
            if self.y < 0 or self.y+self.height > VIR_HEIGHT-56: 
                self.state = 'dead'
                
        elif self.state == 'dead':
            if Globals['scroll']: self.x -= self.vx
            
            if self.y+self.height > VIR_HEIGHT-56: self.y = VIR_HEIGHT-56 - self.height
    
    def jump(self):
        self.vy = self.jumpVelocity    
        
    def reset(self):
        self.x, self.y = self.initX, self.initY
        self.score = 0
        self.r = 0
    
    def render(self, bobbing=0):
        graphics.draw(self.currentSprite, self.x, math.floor(self.y+bobbing+0.5), self.r)
        if self.state == 'controllable':
            graphics.drawNumber(self.score, TEXTURES['numbers-small'], 
                                self.x+self.width, self.y-5)