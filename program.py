from Dependencies import *

class Program:
    def __init__(self):
        self.stateMachine = StateMachine({
            'ready': lambda s: GetReadyState(s),
            'play': lambda s: PlayState(s),
            'play2score': lambda s: Play2OverState(s),
            'score': lambda s: ScoreState(s),
        })
        self.stateMachine.change('ready')

    def update(self, dt): 
        global groundX, BackgroundX
        if Globals['scroll']: 
            groundX = (groundX - GROUND_VELOCITY) % -168
            BackgroundX = (BackgroundX - BACKGROUND_VELOCITY) % -144

        if keyboard.wasPressed('\x1b'): glutLeaveMainLoop()
        self.stateMachine.update(dt)
        

    def render(self): 
        graphics.draw(TEXTURES['background-day'], math.floor(BackgroundX+0.5), 0)
        self.stateMachine.render()
        graphics.draw(TEXTURES['ground'], groundX, VIR_HEIGHT-TEXTURES['ground'].height)