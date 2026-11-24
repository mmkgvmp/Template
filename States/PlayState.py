from Dependencies import *

class PlayState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.pipePairs = [
            PipePair(VIR_WIDTH*1, randint(80, VIR_HEIGHT-86)),
            PipePair(VIR_WIDTH*1+96, randint(80, VIR_HEIGHT-86)), 
            PipePair(VIR_WIDTH*1+96*2, randint(80, VIR_HEIGHT-86)),
            PipePair(VIR_WIDTH*1+96*3, randint(80, VIR_HEIGHT-86)) 
        ]
        
        self.players = [
            Bird(15, 122, 'yellow', 'f'),
            Bird(42, 122, 'blue', 'k')
        ]
        
        self.maxPipePairX = self.pipePairs[len(self.pipePairs)-1].x
    
    def enter(self, paramas = {}):
        Globals['scroll'] = True
    
    def update(self, dt):
        if self.allPlayersDied():
            self.stateMachine.change('ready', {'players' : self.players})
        
        self.maxPipePairX = max(self.pipePairs, key=attrgetter('x')).x

        for player in self.players: player.update(dt, self.pipePairs)

        for pipePair in self.pipePairs:
            pipePair.update(dt)
            
            if pipePair.x + pipePair.width < 0:
                pipePair.x = self.maxPipePairX + 96
                pipePair.reset()
            
    def render(self):
        for player in self.players: player.render()
        for pipePair in self.pipePairs: pipePair.render()
        
    def allPlayersDied(self):
        for player in self.players:
            if not player.isDead:
                return False
            
        return True
