from Dependencies import *

class PlayState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.flappySprite = Texture("Graphics/Flappy.png", GL_NEAREST)
        self.p1 = Player(0, 0, 20, 20, 1)
        self.p2 = Player(40, 40, 20, 20, 2)
    
    def update(self, dt):
        if physics.AABBCollision(self.p1, self.p2): glutLeaveMainLoop()
        self.p1.update()
        self.p2.update()
    
    def render(self):
        glColor3f(1, 1, 1)
        self.p1.render()
        glColor3f(1, 0, 0)
        self.p2.render()