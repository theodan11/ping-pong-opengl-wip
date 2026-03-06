from OpenGL.GL.shaders import compileProgram, compileShader
from OpenGL.GL import *


class Shader:
    def __init__(self, vertex_path, fragment_path):
        self.vertex_shader_source = self.load(vertex_path)
        self.fragment_shader_source = self.load(fragment_path)

        self.program = compileProgram(
            compileShader(self.vertex_shader_source, GL_VERTEX_SHADER),
            compileShader(self.fragment_shader_source, GL_FRAGMENT_SHADER)
        )


    def load(self, path):
        try:
            with open(path, 'r') as file:
                source = file.read()
                return source
        except FileNotFoundError:
            print(f"Error loading the shader: {path}")


    def use(self):
        glUseProgram(self.program)