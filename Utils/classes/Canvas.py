from OpenGL.GL import *
from OpenGL.GLU import *

class Canvas:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        
        self._fbo = glGenFramebuffers(1)
        glBindFramebuffer(GL_FRAMEBUFFER, self._fbo)
        
        self._fboTexture = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, self._fboTexture)
        glTexImage2D(
            GL_TEXTURE_2D, 0, GL_RGBA, 
            self.width, self.height, 
            0, GL_RGBA, GL_UNSIGNED_BYTE, None
        )
        glTexParameter(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
        glTexParameter(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
        
        glFramebufferTexture2D(
            GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, 
            GL_TEXTURE_2D, self._fboTexture, 0
        )
        glBindFramebuffer(GL_FRAMEBUFFER, 0)
        
    def set(self):
        glBindFramebuffer(GL_FRAMEBUFFER, self._fbo)
        glViewport(0, 0, self.width, self.height)
        
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluOrtho2D(0, self.width, self.height, 0)
        
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        glColor3f(1, 1, 1)
        glClear(GL_COLOR_BUFFER_BIT)
        
    def unset(self, win_w, win_h):
        glBindFramebuffer(GL_FRAMEBUFFER, 0)
        glViewport(0, 0, win_w, win_h)
        
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        
        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()
        glClearColor(0, 0, 0, 1)
        glClear(GL_COLOR_BUFFER_BIT)
        
    def draw(self):
        glEnable(GL_TEXTURE_2D)
        glBindTexture(GL_TEXTURE_2D, self._fboTexture)
        glColor(1, 1, 1)
        
        glBegin(GL_QUADS)
        glTexCoord2f(0.0, 0.0); glVertex2f(-1, -1)  
        glTexCoord2f(1.0, 0.0); glVertex2f(1, -1)  
        glTexCoord2f(1.0, 1.0); glVertex2f(1, 1) 
        glTexCoord2f(0.0, 1.0); glVertex2f(-1, 1)
        glEnd()
        
        glDisable(GL_TEXTURE_2D)

