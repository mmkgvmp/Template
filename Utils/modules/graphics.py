from OpenGL.GL import *

def rectangle(x, y, width, height, color = [1, 1, 1, 1]):
    glColor4f(*color)
    glBegin(GL_QUADS)
    
    glVertex2f(x, y)
    glVertex2f(x+width, y)
    glVertex2f(x+width, y+height)
    glVertex2f(x, y+height)
    
    glEnd()

def draw(texture, x, y):
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, texture.id)
    
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0); glVertex2f(x, y+texture.height)  # Bottom-left
    glTexCoord2f(1.0, 0.0); glVertex2f(x+texture.width, y+texture.height)  # Bottom-right
    glTexCoord2f(1.0, 1.0); glVertex2f(x+texture.width, y)  # Top-right
    glTexCoord2f(0.0, 1.0); glVertex2f(x, y)  # Top-left
    glEnd()

    glDisable(GL_TEXTURE_2D)