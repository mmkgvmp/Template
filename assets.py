from Utils.classes.Texture import Texture

TEXTURES = {}

def initTextures():
    TEXTURES.update({
        'ground' :              Texture("Graphics/ground.png"),
        
        'background-day' :      Texture("Graphics/background/background-day.png"),
        'background-night' :    Texture("Graphics/background/background-night.png"),
        
        'numbers-large': [ Texture(f'Graphics/numbers/numbers-large/{i}.png') for i in range(10) ],
        'numbers-medium':[ Texture(f'Graphics/numbers/numbers-medium/{i}.png') for i in range(10) ],  
        'numbers-small': [ Texture(f'Graphics/numbers/numbers-small/{i}.png') for i in range(10) ],
        
        'gameover-text':  Texture('Graphics/ui-text/gameover.png'),
        'get-ready-text': Texture('Graphics/ui-text/get-ready.png'),
        'name-text':      Texture('Graphics/ui-text/name.png'),
        'fire-text':      Texture('Graphics/ui-text/fire.png'),
        'ready':          Texture('Graphics/ui-text/ready.png'),
        'not-ready':      Texture('Graphics/ui-text/not-ready.png'),
        'play-button':    Texture('Graphics/buttons/play-button.png'),
        'scoreboard':     Texture('Graphics/scoreboard.png'),
        'crown':          Texture('Graphics/crown.png'),
        
        'flappy-yellow' : [
                Texture(f'Graphics/flappy-yellow/flappy-yellow_{i}.png') for i in range(3)
        ],
        'flappy-blue' : [
                Texture(f'Graphics/flappy-blue/flappy-blue_{i}.png') for i in range(3)
        ],
        'flappy-red' : [
                Texture(f'Graphics/flappy-red/flappy-red_{i}.png') for i in range(3)
        ],
        
        'pipe' : Texture('Graphics/green-pipes/green-pipes.png')
    })