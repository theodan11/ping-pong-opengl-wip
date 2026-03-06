import pygame as pg
from OpenGL.GL import *

class TextToTexture:
    def __init__(self, text, COLOR = (255,255,0,255)):
        self.font = pg.font.SysFont("Arial", 24)
        self.tex = glGenTextures(1)
        glBindTexture(GL_TEXTURE_2D, self.tex)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
        self.update(text)
        
    def update(self, text, COLOR = (255,255,0,255)):
        self.text = self.font.render(text, False, COLOR)
        self.text=pg.transform.flip(self.text, False, True)

        width, height = self.text.get_size()
        text_data = pg.image.tostring(self.text, "RGBA", True)

        
        glBindTexture(GL_TEXTURE_2D, self.tex)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
        glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)

        glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, width, height, 0, GL_RGBA, GL_UNSIGNED_BYTE,text_data)
        glGenerateMipmap(GL_TEXTURE_2D)