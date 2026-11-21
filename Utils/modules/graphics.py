from OpenGL.GL import *
from Utils.classes.Texture import Texture
import math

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
    
def draw(texture: Texture, x, y, r=0, sx=1, sy=1):
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture.id)
    
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    glPushMatrix()
    glRotate(r, 0, 0, 1); glScale(sx, sy, 1) 
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0); glVertex2f(x, y)  # Top-left
    glTexCoord2f(1.0, 0.0); glVertex2f(x+texture.width, y)  # Top-right
    glTexCoord2f(1.0, 1.0); glVertex2f(x+texture.width, y+texture.height)  # Bottom-right
    glTexCoord2f(0.0, 1.0); glVertex2f(x, y+texture.height)  # Bottom-left
    glEnd()

    glDisable(GL_TEXTURE_2D)
    
    glPopMatrix()

