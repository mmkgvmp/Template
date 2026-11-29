from Dependencies import *

class Program:
    def __init__(self):
        self.stateMachine = StateMachine({
            'start': lambda s: StartState(s),
            'ready': lambda s: GetReadyState(s),
            'play': lambda s: PlayState(s),
            'play2score': lambda s: Play2ScoreState(s),
            'score': lambda s: ScoreState(s),
        })
        self.stateMachine.change('start')

    def update(self, dt): 
        global groundX, BackgroundX
        if mouse.wasPressed('\x1b'): glutLeaveMainLoop()
        
        if Globals['scroll']: 
            groundX = (groundX - GROUND_VELOCITY) % -168
            BackgroundX = (BackgroundX - BACKGROUND_VELOCITY) % -144

        self.stateMachine.update(dt)
        Flux.update(dt)

    def render(self): 
        graphics.draw(TEXTURES['background-day'], math.floor(BackgroundX+0.5), 0)
        self.stateMachine.render()
        graphics.draw(TEXTURES['ground'], groundX, VIR_HEIGHT-TEXTURES['ground'].height)
        graphics.rectangle(0, 0, VIR_WIDTH, VIR_HEIGHT, [0, 0, 0, Globals['transition_alpha']])