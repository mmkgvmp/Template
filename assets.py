from Utils.classes.Texture import Texture

TEXTURES = {}

def initTextures():
    TEXTURES.update({
        'ground' :          Texture("Graphics/ground.png"),
        'background' :      Texture("Graphics/background/background.png"),
        'score_numbers':
            [
                Texture(f'Graphics/numbers/{i}.png') for i in range(10)
            ]
    })