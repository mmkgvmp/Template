from Dependencies import mousePressed, mouseReleased, Globals

def wasPressed(button):
    return button in mousePressed

def wasReleased(button):
    return button in mouseReleased

    