from Utils.classes.Texture import Texture

TEXTURES = {}

def initTextures():
    TEXTURES.update({
        'ground' :              Texture("Graphics/ground.png"),
        
        'background-day' :      Texture("Graphics/background/background-day.png"),
        'background-night' :    Texture("Graphics/background/background-night.png"),
        
        'numbers-large':[
                Texture(f'Graphics/numbers/numbers-large/{i}.png') for i in range(10)
            ],
        'numbers-medium':[
                Texture(f'Graphics/numbers/numbers-medium/{i}.png') for i in range(10)
            ],  
        'numbers-small':[
                Texture(f'Graphics/numbers/numbers-small/{i}.png') for i in range(10)
            ],
        
        'gameover-text': Texture('Graphics/ui-text/gameover.png'),
        'scoreboard':    Texture('Graphics/scoreboard.png'),
        
        'crown':         Texture('Graphics/crown.png')
    })