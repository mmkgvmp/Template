from Utils.classes.BaseState import BaseState

class StateMachine:
    def __init__(self, states):
        self.states = states
        self.current = BaseState(self)
    
    def change(self, statename, paramas = None):
        self.current.exit()
        self.current = self.states[statename](self)
        self.current.enter()

    def update(self, dt): self.current.update(dt)
    def render(self): self.current.render()
        