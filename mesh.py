import numpy as np
from OpenGL.GL import *

class Mesh:
    def __init__(self, vertices, indices = None):
        self.vertices = np.array(vertices, dtype=np.float32)
        self.vertex_count = len(self.vertices) // 8

        if indices is not None:
            self.indicies = np.array(indices, dtype=np.uint32)
        else:
            self.indicies = np.array([0,0,0], dtype=np.uint32)

        self.vao = glGenVertexArrays(1)


        glBindVertexArray(self.vao)

        self.vbo = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, self.vbo)
        glBufferData(GL_ARRAY_BUFFER, self.vertices.nbytes, self.vertices, GL_STATIC_DRAW )

        if (len(self.indicies) > 0):
            self.ebo = glGenBuffers(1)
            glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, self.ebo)
            glBufferData(GL_ELEMENT_ARRAY_BUFFER, self.indicies.nbytes, self.indicies, GL_STATIC_DRAW)

        glEnableVertexAttribArray(0)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(0))

        glEnableVertexAttribArray(1)
        glVertexAttribPointer(1, 2, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(12))

        glEnableVertexAttribArray(2)
        glVertexAttribPointer(2, 3, GL_FLOAT, GL_FALSE, 32, ctypes.c_void_p(20))
        
    def compute_aabb(self):
        positions = self.vertices.reshape(-1, 8)[:, 0:3]
        min_x = positions[:,0].min()
        min_y = positions[:,1].min()
        min_z = positions[:,2].min()

        max_x = positions[:,0].max()
        max_y = positions[:,0].max()
        max_z = positions[:,0].max()

        mesh_min = np.array([min_x, min_y, min_z])
        mesh_max = np.array([max_x, max_y, max_z])

        return mesh_min, mesh_max

    def draw(self):
        glBindVertexArray(self.vao)
        if(len(self.indicies)> 0):
            glDrawElements(GL_TRIANGLES, len(self.indicies), GL_UNSIGNED_INT, None)
        else:
            glDrawArrays(GL_TRIANGLES, 0, self.vertex_count)


    def destroy(self):
        glDeleteVertexArrays(1, (self.vao, ))

        if(len(self.indicies)> 0):
            glDeleteBuffers(2, (self.ebo, self.vbo))

        else:
            glDeleteBuffers(1, (self.vbo,))