from Dependencies import *

class Program:
    def __init__(self):
        self.stateMachine = StateMachine({
            'pika': lambda s: PikaState(s),
            'dvd': lambda s: DVDState(s),
        })
        self.stateMachine.change('pika')
        
    
    def update(self, dt):
    
        if keyboard.wasPressed('\x1b'): glutLeaveMainLoop()
        self.stateMachine.update(dt)

    def render(self):
        self.stateMachine.render()