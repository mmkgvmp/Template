from Dependencies import *

class GetReadyState(BaseState):
    def enter(self, paramas={}):
        Globals['scroll'] = True
        Flux.to(Globals, 'transition_alpha', 0, 0.5)
        
        self.birds = paramas['birds']
        for bird in self.birds: bird.reset()
        for bird in self.birds: bird.animation.speed = 1

    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        
        self.readyText = TEXTURES['get-ready-text']
        self.fireText = TEXTURES['fire-text']
        self.p1Ready = False
        self.p2Ready = False
        
        self.timer = 0
        self.readytimer = 0

    def update(self, dt): 
        self.timer += dt
        for bird in self.birds: bird.animation.update(dt)
            
        if keyboard.wasPressed(Globals['p1']):
            self.p1Ready = True
        if keyboard.wasPressed(Globals['p2']):
            self.p2Ready = True
            
        if self.p1Ready and self.p2Ready:
            self.readytimer += dt
            
        if self.readytimer >= 0.5:
            self.stateMachine.change('play', {
                'birds' : self.birds
            })
    
    def render(self):
        graphics.draw(self.fireText, VIR_WIDTH/2-self.fireText.width/2, 
                      VIR_HEIGHT/2-self.fireText.height/2-10 + 
                       math.sin(self.timer*8)*2)
        graphics.draw(self.readyText, (VIR_WIDTH-self.readyText.width)/2, 20)
        
        for bird in self.birds: bird.render(math.sin(bird.x+self.timer*6)*3)

        if self.p1Ready:
            graphics.draw(TEXTURES['ready'], 16, VIR_HEIGHT/2+20)
        else:
            graphics.draw(TEXTURES['not-ready'], 16, VIR_HEIGHT/2+20)
            
        if self.p2Ready:
            graphics.draw(TEXTURES['ready'], 44, VIR_HEIGHT/2+20)
        else:
            graphics.draw(TEXTURES['not-ready'], 44, VIR_HEIGHT/2+20)
        