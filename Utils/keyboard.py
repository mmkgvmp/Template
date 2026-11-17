from Dependencies import keysPressed, keysReleased, keysDown

def wasPressed(key): return key.lower() in keysPressed
def wasReleased(key): return key.lower() in keysReleased
def isDown(key): return key.lower() in keysDown