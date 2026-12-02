from Dependencies import *

class StartState(BaseState): 
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.timer = 0
        self.birds = [
            Bird(15, 122, 'yellow', Globals['p1']),
            Bird(42, 122, 'blue', Globals['p2'])
        ]
        for bird in self.birds: bird.state = 'dead'
        
        self.startButton = Button(VIR_WIDTH/2-25, VIR_HEIGHT/2-14, TEXTURES['play-button'])
        
    def update(self, dt):
        self.timer += dt
        for bird in self.birds: bird.animation.update(dt)
        
        if keyboard.wasPressed(' ') or self.startButton.isPressed():
            Flux.to(Globals, 'transition_alpha', 1, 0.5).onComplete(lambda: 
                self.stateMachine.change('ready', {
                    'birds' : self.birds
                })
            )
                        
        self.startButton.update(dt)

    def render(self): 
        for bird in self.birds: bird.render(math.sin(bird.x+self.timer*6)*3)
        graphics.draw(TEXTURES['name-text'], VIR_WIDTH/2-TEXTURES['name-text'].width/2, 20)
        self.startButton.render()