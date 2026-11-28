from Dependencies import *

class StartState(BaseState): 
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.timer = 0
        self.birds = [
            {
                'image': Texture('Graphics/flappy-yellow/flappy-yellow_1.png'),
                'x' : 15,
                'y' : 122,
                'amount' : 0
            },
            {
                'image': Texture('Graphics/flappy-blue/flappy-blue_1.png'),
                'x' : 42,
                'y' : 122,
                'amount': 0
            }
        ]
        
        self.startButton = Button(VIR_WIDTH/2-25, VIR_HEIGHT/2-14, TEXTURES['play-button'],
                                  self._go)
    def update(self, dt):
        if keyboard.wasPressed(' '):
            self._go()
            
        self.timer += dt
        for bird in self.birds:
            bird['amount'] = math.sin(bird['x']+self.timer*6)*3

        self.startButton.update(dt)
        
    def _go(self):
        self.stateMachine.change('ready', {
            'birds' : self.birds,
            'timer' : self.timer
        })
    
    def render(self): 
        for bird in self.birds:
            graphics.draw(bird['image'], bird['x'], bird['y']+bird['amount'])
        graphics.draw(TEXTURES['name-text'], VIR_WIDTH/2-TEXTURES['name-text'].width/2, 20)
        self.startButton.render()