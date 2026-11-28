from Dependencies import *

class GetReadyState(BaseState):
    def enter(self, paramas={}):
        Globals['scroll'] = True

    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        
        self.readyText = TEXTURES['get-ready-text']
        self.fireText = TEXTURES['fire-text']
        self.p1Ready = False
        self.p2Ready = False
        
        self.timer = 0
        self.readytimer = 0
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

    def update(self, dt): 
        self.timer += dt
        for bird in self.birds:
            bird['amount'] = math.sin(bird['x']+self.timer*6)*3
            
        if keyboard.wasPressed(Globals['p1']):
            self.p1Ready = True
        if keyboard.wasPressed(Globals['p2']):
            self.p2Ready = True
            
        if self.p1Ready and self.p2Ready:
            self.readytimer += dt
            
        if self.readytimer > 0.5:
            self.stateMachine.change('play')
    
    def render(self):
        graphics.draw(self.fireText, (VIR_WIDTH-self.fireText.width)/2, (VIR_HEIGHT-self.fireText.height)/2 - 10)
        graphics.draw(self.readyText, (VIR_WIDTH-self.readyText.width)/2, 20)
        for bird in self.birds:
            graphics.draw(bird['image'], bird['x'], bird['y']+bird['amount'])
            
        if self.p1Ready:
            graphics.draw(TEXTURES['ready'], 16, VIR_HEIGHT/2+20)
        else:
            graphics.draw(TEXTURES['not-ready'], 16, VIR_HEIGHT/2+20)
            
        if self.p2Ready:
            graphics.draw(TEXTURES['ready'], 44, VIR_HEIGHT/2+20)
        else:
            graphics.draw(TEXTURES['not-ready'], 44, VIR_HEIGHT/2+20)
        