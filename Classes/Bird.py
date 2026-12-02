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
        
        self.vy = 0
        self.vx = 1
        self.jumpVelocity = -2.3
        self.maxFallVelocity = 5
        
        self.flapTimer = 0
        self.flapDuration = 0.25
        self.flapSpeed = 1.6
        
        self.color = color
        self.animation = Animation(TEXTURES[f'flappy-{color}'], 100)
        self.score = 0

        self.width = self.animation.current.width
        self.height = self.animation.current.height
        
    def update(self, dt, pipePairs : list[PipePair] = None):
        self.animation_handler(dt)
        self.vy = min(self.vy+GRAVITY, self.maxFallVelocity)
        self.y += self.vy
        self.r = max(math.floor(self.vy/self.maxFallVelocity*90), -18)

        if self.state == 'controllable':
            self.animation.update(dt)
            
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
            
    def animation_handler(self, dt):
        if self.animation.speed == self.flapSpeed: self.flapTimer += dt
        
        if self.flapTimer >= self.flapDuration:
            self.animation.speed = 1
            self.flapTimer = 0
            
        if self.vy > self.maxFallVelocity/1.5: 
            self.animation.speed = self.maxFallVelocity - self.vy
    
    def jump(self):
        self.animation.speed = self.flapSpeed
        self.vy = self.jumpVelocity    
        
    def reset(self):
        self.x, self.y = self.initX, self.initY
        self.score = 0
        self.r = 0
    
    def render(self, bobbing=0):
        self.animation.draw(self.x, self.y+bobbing, self.r)
        if self.state == 'controllable':
            graphics.drawNumber(self.score, TEXTURES['numbers-small'], self.x+self.width, self.y-5)