from Dependencies import *

class StartState(BaseState): 
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        
    def update(self, dt): pass
    
    def render(self): pass