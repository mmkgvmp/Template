from Dependencies import *

class PlayState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.flappy = Texture("Graphics/flappy-yellow/flappy-yellow_1.png")
    def update(self, dt):
        pass
    
    def render(self):
        # graphics.rectangle(0, 0, 100, 100)
        graphics.draw(self.flappy, VIR_WIDTH-self.flappy.width, 0)