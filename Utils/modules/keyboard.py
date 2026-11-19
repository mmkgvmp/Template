from Dependencies import keysPressed, keysReleased, keysDown

def wasPressed(key): 
    if isinstance(key, (str)): 
        return key.lower() in keysPressed
    else:
        return key in keysPressed
    
def wasReleased(key): 
    if isinstance(key, (str)): 
        return key.lower() in keysReleased
    else:
        return key in keysReleased

def isDown(key): 
    if isinstance(key, (str)): 
        return key.lower() in keysDown
    else:
        return key in keysDown