from Dependencies import *
from program import Program

program = None
def init():
    global program
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(0, WIN_WIDTH, 0, WIN_HEIGHT)
    
    dummy_tex = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, dummy_tex)
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, 1, 1, 0, GL_RGBA, GL_UNSIGNED_BYTE, b"\xff\xff\xff\xff")
    glDeleteTextures([dummy_tex])
    
    program = Program()
    
def display():
    global program
    glClear(GL_COLOR_BUFFER_BIT)
    program.render()
    glutSwapBuffers()
    
def timer(dt):
    global program
    program.update(1/dt)
    glutPostRedisplay()
    keysPressed.clear()
    keysReleased.clear()
    glutTimerFunc(16, timer, dt)

def main():
    glutInit()
    glutSetKeyRepeat(GLUT_KEY_REPEAT_OFF)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(WIN_WIDTH, WIN_HEIGHT)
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