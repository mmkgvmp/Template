from Utils.classes.BaseState import BaseState

class StateMachine:
    def __init__(self, states):
        self.states = states
        self.current = BaseState(self)
    
    def change(self, statename, paramas = {}):
        self.current.exit()
        self.current = self.states[statename](self)

        self.current.enter(paramas)

    def update(self, dt): self.current.update(dt)
    def render(self): self.current.render()
        