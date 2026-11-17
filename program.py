from Dependencies import *

class Program:
    def __init__(self):
        self.stateMachine = StateMachine({
            'pika': lambda s: PikaState(s),
            'dvd': lambda s: DVDState(s),
        })
        self.stateMachine.change('pika')
        self.taha = "I love hoda"
    
    def update(self, dt):
        print(self.taha)
        if keyboard.wasPressed('\x1b'): glutLeaveMainLoop()
        self.stateMachine.update(dt)

    def render(self):
        self.stateMachine.render()