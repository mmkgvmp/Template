from Dependencies import *

class PlayState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.bird = Bird(27, 122, 'yellow')
        self.pipePairs = [
            PipePair(VIR_WIDTH*2, randint(80, VIR_HEIGHT-86)),
            PipePair(VIR_WIDTH*2+96, randint(80, VIR_HEIGHT-86)), 
            PipePair(VIR_WIDTH*2+96*2, randint(80, VIR_HEIGHT-86)) 
        ]
        self.maxPipePairX = self.pipePairs[2].x
    
    def enter(self, paramas = {}):
        Globals['scroll'] = True
    
    def update(self, dt):
        self.bird.update(dt)
        self.maxPipePairX = max(self.pipePairs[0].x, self.pipePairs[1].x, self.pipePairs[2].x)

        for pipePair in self.pipePairs:
            pipePair.update(dt)
            
            if pipePair.x + pipePair.width < 0:
                pipePair.x = self.maxPipePairX + 96
                pipePair.reset()
            
            if self.bird.x > pipePair.x + pipePair.width and not pipePair.counted: 
                self.bird.score += 1
                pipePair.counted = True
                
            for _, pipe in pipePair.pipes.items():
                if physics.AABBCollision(self.bird, pipe): self.die()
                
        if self.bird.y < 0 or self.bird.y+self.bird.height > VIR_HEIGHT-56: 
            self.die()

    def render(self):
        self.bird.render()
        for pipePair in self.pipePairs: pipePair.render()
        graphics.drawNumber(self.bird.score , VIR_WIDTH/2-4 , 35)
        
    def die(self):
        self.stateMachine.change('ready')
