from Dependencies import *

class PikaState(BaseState):
    def __init__(self, stateMachine=None):
        super().__init__(stateMachine)
        self.pika = Texture("Graphics/pika.png")
        self.pikaX = 0
        self.pikaY = WIN_HEIGHT-self.pika.height
        
    def update(self, dt):
        if keyboard.wasPressed('\x20'):
            self.stateMachine.change('dvd')
        
        if keyboard.isDown('w'):
            self.pikaY += 5
        elif keyboard.isDown('s'):
            self.pikaY -= 5
            
        if keyboard.isDown('d'):
            self.pikaX += 5
        elif keyboard.isDown('a'):
            self.pikaX -= 5
    
    def render(self):
        # graphics.circle(WIN_WIDTH/2+50, WIN_HEIGHT/2, 20)
        graphics.circleO(WIN_WIDTH/2-50, WIN_HEIGHT/2, 20)
        # graphics.draw(self.pika, self.pikaX, self.pikaY)
