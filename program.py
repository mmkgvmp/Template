from Dependencies import *

class Program:
    def __init__(self):
        self.stateMachine = StateMachine({
            'play': lambda s: PlayState(s),
        })
        self.stateMachine.change('play')
        
    def update(self, dt):
        if keyboard.wasPressed('\x1b'): glutLeaveMainLoop()
        self.stateMachine.update(dt)

    def render(self):
        glPushMatrix(); glScale(SCALE, SCALE, 1)
        self.stateMachine.render()
        glPopMatrix()