from PIL import Image
from OpenGL.GL import *

class Texture:
    def __init__(self, image_path):
        self.image = Image.open(image_path).convert("RGBA")
        self.image = self.image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        self.imageData = self.image.tobytes()
        self.width, self.height = self.image.size
        self.id = glGenTextures(1)
        
        glBindTexture(GL_TEXTURE_2D, self.id)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_NEAREST)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_NEAREST)
        
        glTexImage2D(
            GL_TEXTURE_2D, 0, GL_RGBA, self.width, self.height, 
                        0, GL_RGBA, GL_UNSIGNED_BYTE, self.imageData
        )
        