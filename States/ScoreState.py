from Dependencies import *

class ScoreState(BaseState): 
    def enter(self, paramas={}):
        self.players = paramas['players']
        self.pipePairs = paramas['pipePairs']
        
        Flux.to(
            self, 'sb_y', VIR_HEIGHT/2-TEXTURES['scoreboard'].height/2 - 30, 2
        ).ease(Ease.out_back)
        
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.startButton = Button(VIR_WIDTH/2-25, VIR_HEIGHT/2+10, TEXTURES['play-button'])
        self.sb_y = -TEXTURES['scoreboard'].height
        
    def update(self, dt):
        if keyboard.wasPressed(' ') or self.startButton.isPressed():
            Flux.to(Globals, 'transition_alpha', 1, 0.5).onComplete(lambda: 
                self.stateMachine.change('ready', {
                    'birds' : self.players
                })
            )

        for player in self.players: player.update(dt)
        self.startButton.update(dt)
            
    def render(self):
        x = VIR_WIDTH/2-TEXTURES['scoreboard'].width/2
        pw, ph = self.players[0].width, self.players[0].height
        
        for pipePair in self.pipePairs: pipePair.render()
        for player in self.players: player.render()
        graphics.draw(TEXTURES['scoreboard'], x, self.sb_y)
        
        graphics.draw(self.players[0].animation.frames[0], x+pw*1.9, self.sb_y+ph*1.5)
        graphics.drawNumber(self.players[0].score, TEXTURES['numbers-medium'], x+36, self.sb_y+35)

        graphics.draw(self.players[1].animation.frames[0], x+pw*3.75, self.sb_y+ph*1.5)
        graphics.drawNumber(self.players[1].score, TEXTURES['numbers-medium'], x+68, self.sb_y+35)
        
        if self.players[0].score > self.players[1].score:
            self.players[0].isWinner, self.players[1].isWinner = True, False
            graphics.draw(TEXTURES['crown'], x+33, self.sb_y+10)
        elif self.players[0].score < self.players[1].score:
            self.players[1].isWinner, self.players[0].isWinner = True, False
            graphics.draw(TEXTURES['crown'], x+65, self.sb_y+10)
            
        self.startButton.render()