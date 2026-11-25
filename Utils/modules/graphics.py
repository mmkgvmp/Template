from Dependencies import *
from assets import TEXTURES

def rectangle(x, y, width, height, color=[1, 1, 1]):
    glColor3f(*color)
    glBegin(GL_QUADS)
    
    glVertex2f(x, y)
    glVertex2f(x+width, y)
    glVertex2f(x+width, y+height)
    glVertex2f(x, y+height)
    
    glEnd()

def circle(cx, cy, r):
    glBegin(GL_TRIANGLE_FAN)
    
    glVertex2f(cx, cy)
    for i in range(101):
        a = i*2*math.pi/100
        x = cx + r*math.cos(a)
        y = cy + r*math.sin(a)
        glVertex2f(x, y)

    glEnd()
    
def polygon(verticies):
    glBegin(GL_POLYGON)
    for vx, vy in verticies:
        glVertex2f(vx, vy)
    glEnd()
    
def draw(texture, x, y, r=0, sx=1, sy=1):
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture.id)
    
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    glPushMatrix()
    glTranslate(x, y, 0); glRotate(r, 0, 0, 1); glTranslate(-x, -y, 0)
    glScale(sx, sy, 1) 
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0); glVertex2f(x, y+texture.height)  
    glTexCoord2f(1.0, 0.0); glVertex2f(x+texture.width, y+texture.height)  
    glTexCoord2f(1.0, 1.0); glVertex2f(x+texture.width, y)  
    glTexCoord2f(0.0, 1.0); glVertex2f(x, y)  
    glEnd()

    glDisable(GL_TEXTURE_2D)
    
    glPopMatrix()

def drawNumber(n, socreFont, x, y):
    score_numbers = socreFont  
    width = 0
    
    number = n
    while True:
        digit = number%10
        width += score_numbers[digit].width
        number //= 10
        if number == 0: break

    number = n
    offset = width/2 - score_numbers[n%10].width/2
    while True:
        digit = number%10
        number //= 10

        draw(score_numbers[digit], math.ceil(x+offset), y)
        offset -= score_numbers[number%10].width
        
        if number == 0: return
