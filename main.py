from Dependencies import *
from program import Program

program = None

fbo = None
fbo_texture = None
def init_fbo():
    global fbo, fbo_texture
    
    fbo = glGenFramebuffers(1)
    glBindFramebuffer(GL_FRAMEBUFFER, fbo)
    
    fbo_texture = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, fbo_texture)
    glTexImage2D(
        GL_TEXTURE_2D, 0, GL_RGB, 
        VIR_WIDTH, VIR_HEIGHT, 
        0, GL_RGB, GL_UNSIGNED_BYTE, None
    )
    
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
    
    glFramebufferTexture2D(GL_FRAMEBUFFER, GL_COLOR_ATTACHMENT0, 
                           GL_TEXTURE_2D, fbo_texture, 0)
    
    glBindFramebuffer(GL_FRAMEBUFFER, 0)

def init():
    global program
    init_fbo()
    program = Program()
    
def timer(dt):
    program.update(1/dt)
    glutPostRedisplay()
    keysPressed.clear()
    keysReleased.clear()
    glutTimerFunc(16, timer, dt)

def draw_fullscreen():
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, fbo_texture)
    glColor(1, 1, 1)
    
    glBegin(GL_QUADS)
    glTexCoord2f(0.0, 0.0); glVertex2f(-1, -1)  
    glTexCoord2f(1.0, 0.0); glVertex2f(1, -1)  
    glTexCoord2f(1.0, 1.0); glVertex2f(1, 1) 
    glTexCoord2f(0.0, 1.0); glVertex2f(-1, 1)
    glEnd()
    
    glDisable(GL_TEXTURE_2D)

def display():
    # 1. Small canvas
    glBindFramebuffer(GL_FRAMEBUFFER, fbo)
    glViewport(0, 0, VIR_WIDTH, VIR_HEIGHT)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, VIR_WIDTH, VIR_HEIGHT, 0)
    
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    
    glClear(GL_COLOR_BUFFER_BIT)
    program.render()
    
    # 2. Big canvas
    glBindFramebuffer(GL_FRAMEBUFFER, 0)
    glViewport(0, 0, WIN_WIDTH, WIN_HEIGHT)
    
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    glClearColor(0, 0, 0, 1)
    glClear(GL_COLOR_BUFFER_BIT)
    draw_fullscreen()    
    
    glutSwapBuffers()

def main():
    glutInit()
    glutSetKeyRepeat(GLUT_KEY_REPEAT_OFF)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(math.floor(WIN_WIDTH), math.floor(WIN_HEIGHT))
    glutCreateWindow(b"OpenGL")
    
    init()
    
    glutKeyboardFunc(keyboard_pressed)
    glutKeyboardUpFunc(keyboard_released)
    glutSpecialFunc(skeyboard_pressed)
    glutSpecialUpFunc(skeyboard_released)
    glutTimerFunc(16, timer, 60)
    glutDisplayFunc(display)
    glutMainLoop()
    
def keyboard_pressed(key, x, y):  
    keysPressed.add(key.decode().lower())
    keysDown.add(key.decode().lower())
    
def keyboard_released(key, x, y): 
    keysReleased.add(key.decode().lower())
    keysDown.remove(key.decode().lower())
    
def skeyboard_pressed(key, x, y):  
    keysPressed.add(key)
    keysDown.add(key)
    
def skeyboard_released(key, x, y): 
    keysReleased.add(key)
    keysDown.remove(key)

main()