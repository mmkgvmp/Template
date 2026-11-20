from Dependencies import *

class Program:
    def __init__(self):
        global textures
        textures = initTextures()
        
        self.stateMachine = StateMachine({
            'play': lambda s: PlayState(s),
        })
        self.stateMachine.change('play')

    def update(self, dt):
        if keyboard.wasPressed('\x1b'): glutLeaveMainLoop()
        self.stateMachine.update(dt)

    def render(self):
        graphics.draw(textures['background'], 0, 0)
        self.stateMachine.render()
        graphics.draw(textures['ground'], 0, VIR_HEIGHT-textures['ground'].height)