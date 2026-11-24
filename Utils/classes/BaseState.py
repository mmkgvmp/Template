class BaseState:
    def __init__(self, stateMachine = None): self.stateMachine = stateMachine
    def update(self, dt): NotImplemented
    def render(self): NotImplemented
    def enter(self, paramas = {}): NotImplemented
    def exit(self): NotImplemented