from Dependencies import *

class ScoreState(BaseState): 
    def enter(self, paramas={}):
        self.players = paramas['players']
        self.pipePairs = paramas['pipePairs']
        
        self.startButton = Button(VIR_WIDTH/2-25, VIR_HEIGHT/2, TEXTURES['play-button'],
                                  self._go)
        
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        
    def update(self, dt):
        self.startButton.update(dt)
         
        if keyboard.wasPressed(' '):
            self._go()
            
    def render(self):
        x = math.floor(VIR_WIDTH/2-TEXTURES['scoreboard'].width/2)
        y = math.floor(VIR_HEIGHT/2-TEXTURES['scoreboard'].height/2) - 30
        for pipePair in self.pipePairs: pipePair.render()
        for player in self.players: player.render()
        graphics.draw(TEXTURES['scoreboard'], x, y)
        graphics.drawNumber(self.players[0].score, TEXTURES['numbers-medium'], 
                            x+36, y+35)
        graphics.drawNumber(self.players[1].score, TEXTURES['numbers-medium'], 
                            x+68, y+35)
        
        if self.players[0].score > self.players[1].score:
            graphics.draw(TEXTURES['crown'], x+33, y+10)
        elif self.players[0].score < self.players[1].score:
            graphics.draw(TEXTURES['crown'], x+65, y+10)
            
        self.startButton.render()
            
    def _go(self):
        self.stateMachine.change('ready')
        
        