from Dependencies import *
from program import Program
from assets import *

program = None
canvas = None

def init():
    global program, canvas, textures
    canvas = Canvas(VIR_WIDTH, VIR_HEIGHT)
    program = Program()
    
    textures = initTextures()
    
    
def timer(dt):
    Tween.update(1/dt)
    program.update(1/dt)
    glutPostRedisplay()
    keysPressed.clear()
    keysReleased.clear()
    mousePressed.clear()
    mouseReleased.clear()
    glutTimerFunc(16, timer, dt)

def display():
    # 1. Small canvas
    glClear(GL_COLOR_BUFFER_BIT)
    canvas.set()
    program.render()
    canvas.unset(WIN_WIDTH, WIN_HEIGHT)

    canvas.draw()    
    glutSwapBuffers()

def main():
    global textures
    glutInit()
    glutSetKeyRepeat(GLUT_KEY_REPEAT_OFF)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA)
    glutInitWindowSize(math.floor(WIN_WIDTH), math.floor(WIN_HEIGHT))
    glutInitWindowPosition(10, 10)
    glutCreateWindow(b"OpenGL")
    
    initTextures()
    init()
    
    glutIgnoreKeyRepeat(1)
    glutKeyboardFunc(keyboard_pressed)
    glutKeyboardUpFunc(keyboard_released)
    glutSpecialFunc(skeyboard_pressed)
    glutSpecialUpFunc(skeyboard_released)
    glutMouseFunc(mouse_click)  
    glutTimerFunc(16, timer, 60)
    glutDisplayFunc(display)
    glutMainLoop()
    
def keyboard_pressed(key, x, y):  
    if key == b',': return
    keysPressed.add(key.decode().lower())
    keysDown.add(key.decode().lower())
    
def keyboard_released(key, x, y): 
    if key == b',': return
    keysReleased.add(key.decode().lower())
    keysDown.remove(key.decode().lower())
    
def skeyboard_pressed(key, x, y):  
    if key == b',': return
    keysPressed.add(key)
    keysDown.add(key)
    
def skeyboard_released(key, x, y): 
    if key == b',': return
    keysReleased.add(key)
    keysDown.remove(key)

def mouse_click(button, state, x, y):
    Globals['mouse'] = (x / SCALE, y / SCALE)
    if state == GLUT_DOWN:
        mousePressed.add(button)
    elif state == GLUT_UP:
        mouseReleased.add(button)
    

main()