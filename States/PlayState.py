from Dependencies import *

class PlayState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.bird = Bird(27, 122, 'yellow')
    
    def update(self, dt):
        self.bird.update(dt)
    
    def render(self):
        self.bird.render()