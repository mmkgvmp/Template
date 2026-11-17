from Dependencies import *

class DVDState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.Dvd = Texture("Graphics/DVD.png")
        self.DvdX = WIN_WIDTH/2 - self.Dvd.width/2
        self.DvdY = WIN_HEIGHT/2 + self.Dvd.height/2
        
        self.DvdDx = randint(100, 200) if randint(1, 2) == 1 else -randint(100, 200)
        self.DvdDy = randint(75, 150) if randint(1, 2) == 1 else -randint(75, 150)
        
    def update(self, dt):
        if keyboard.wasPressed('\x20'):
            self.stateMachine.change('pika')
            
        self.DvdX += self.DvdDx*dt
        self.DvdY += self.DvdDy*dt
        
        if self.DvdX <= 0:
            self.DvdX = 0
            self.DvdDx = -self.DvdDx
        elif self.DvdX + self.Dvd.width > WIN_WIDTH:
            self.DvdX = WIN_WIDTH - self.Dvd.width
            self.DvdDx = -self.DvdDx
            
        if self.DvdY <= 0:
            self.DvdY = 0
            self.DvdDy = -self.DvdDy
        elif self.DvdY + self.Dvd.height > WIN_HEIGHT:
            self.DvdY = WIN_WIDTH - self.Dvd.height
            self.DvdDy = -self.DvdDy
            
    def render(self):
        graphics.draw(self.Dvd, self.DvdX, self.DvdY)
