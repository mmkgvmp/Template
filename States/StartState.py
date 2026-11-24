from Dependencies import *

class StartState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.name = Texture("Graphics/ui-text/name.png")
        self.bird = Texture("Graphics/flappy-yellow/flappy-yellow_1.png")
        self.startBtn = Texture("Graphics/ui-text/start-button.png")
        self.topBtn = Texture("Graphics/ui-text/topscore.png")

        # ترتيب العناصر زي الصورة المرجعية (إحداثيات virtual 144x256)
        self.nameX = (VIR_WIDTH - self.name.width) // 2
        self.nameY = 62
        self.birdX = (VIR_WIDTH - self.bird.width) // 2
        self.birdY = 104

        gap = 12
        total = self.startBtn.width + gap + self.topBtn.width
        x0 = (VIR_WIDTH - total) // 2
        self.btnY = 131
        self.startX = x0
        self.topX = x0 + self.startBtn.width + gap

        self.pressed = False

    def enter(self, paramas={}):
        Globals['scroll'] = True
        Globals['mouse'] = None

    def _onStart(self, mx, my):
        return (self.startX <= mx <= self.startX + self.startBtn.width and
                self.btnY <= my <= self.btnY + self.startBtn.height)

    def _go(self):
        Globals['mouse'] = None
        self.stateMachine.change('ready')

    def update(self, dt):
        click = Globals.get('mouse')
        if click:
            x, y, down = click
            if down and self._onStart(x, y):
                self.pressed = True
            elif not down:
                if self.pressed and self._onStart(x, y):
                    self.pressed = False
                    self._go()
                    return
                self.pressed = False

        if keyboard.wasPressed(' '):
            self._go()

    def render(self):
        graphics.draw(self.name, self.nameX, self.nameY)
        graphics.draw(self.bird, self.birdX, self.birdY)
        graphics.draw(self.startBtn, self.startX, self.btnY + (1 if self.pressed else 0))
        graphics.draw(self.topBtn, self.topX, self.btnY)