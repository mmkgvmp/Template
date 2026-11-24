from Dependencies import *
from assets import TEXTURES

class GetReadyState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.bird = Texture("Graphics/flappy-yellow/flappy-yellow_1.png")
        self.button = Texture("Graphics/buttons/play-button.png")
        self.btnX = (VIR_WIDTH - self.button.width) // 2
        self.btnY = 140

    def update(self, dt):
        if keyboard.wasPressed(' '):
            self.stateMachine.change('play')

    def render(self):
        graphics.draw(TEXTURES['get ready '], (VIR_WIDTH - 100) // 2, 50)
        graphics.draw(self.bird, 40, 105)
        graphics.draw(self.button, self.btnX, self.btnY)