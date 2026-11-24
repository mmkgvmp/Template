from Utils.classes.Texture import Texture

TEXTURES = {}

def initTextures():
    TEXTURES.update({
        'ground' :          Texture("Graphics/ground.png"),
        'background-day' :      Texture("Graphics/background/background-day.png"),
        'background-night' :      Texture("Graphics/background/background-night.png"),
        'get ready ':              Texture ("Graphics/ui-text/get-ready.png"),
        'score_numbers':
            [
                Texture(f'Graphics/numbers/{i}.png') for i in range(10)
            ],
        'gameover-text': Texture('Graphics/ui-text/gameover.png'),
        'scoreboard': Texture('Graphics/scoreboard.png')
    })