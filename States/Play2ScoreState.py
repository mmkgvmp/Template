from Dependencies import *

class Play2ScoreState(BaseState):
    def enter(self, paramas={}):
        Globals['scroll'] = False
        self.players = paramas['players']
        self.pipePairs = paramas['pipePairs']
     
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        
    def update(self, dt):
        if self._all_players_touched_ground():
            self.stateMachine.change('score', {
                'players' : self.players,
                'pipePairs' : self.pipePairs
            })
            
        for player in self.players: player.update(dt)
    
    def render(self): 
        for pipePair in self.pipePairs: pipePair.render()
        for player in self.players: player.render()
        
    def _all_players_touched_ground(self):
        for player in self.players:
            if player.y+player.height < VIR_HEIGHT-57:
                return False
            
        return True