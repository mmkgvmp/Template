from Dependencies import *

class GetReadyState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        
    def enter(self, paramas={}):
        Globals['scroll'] = True

    def update(self, dt): 
        if keyboard.wasPressed(' '): self.stateMachine.change('play')
    
    def render(self): pass