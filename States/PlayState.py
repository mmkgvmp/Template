from Dependencies import *

class PlayState(BaseState):
    def enter(self, paramas={}):
        self.players = [
            Bird(15, 122, 'yellow', Globals['p1']),
            Bird(42, 122, 'blue', Globals['p2'])
        ]
        
        for player in self.players: player.jump()
    
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.pipePairs = [
            PipePair(VIR_WIDTH*1, randint(80, VIR_HEIGHT-86)),
            PipePair(VIR_WIDTH*1+96, randint(80, VIR_HEIGHT-86)), 
            PipePair(VIR_WIDTH*1+96*2, randint(80, VIR_HEIGHT-86)),
            PipePair(VIR_WIDTH*1+96*3, randint(80, VIR_HEIGHT-86)) 
        ]
        
        self.maxPipePairX = self.pipePairs[len(self.pipePairs)-1].x
    
    def update(self, dt):
        if self._all_players_died():
            self.stateMachine.change('play2score', {
                'players' : self.players,
                'pipePairs' : self.pipePairs
            })
        
        self.maxPipePairX = max(self.pipePairs, key=attrgetter('x')).x

        for player in self.players: player.update(dt, self.pipePairs)

        for pipePair in self.pipePairs:
            pipePair.update(dt)
            
            if pipePair.x + pipePair.width < 0:
                pipePair.x = self.maxPipePairX + 96
                pipePair.reset()
            
    def render(self):
        for pipePair in self.pipePairs: pipePair.render()
        for player in self.players: player.render()
        
    def _all_players_died(self):
        for player in self.players:
            if not player.isDead:
                return False
            
        return True
