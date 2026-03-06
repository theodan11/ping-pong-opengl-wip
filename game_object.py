from OpenGL.GL import *



class GameObject:
    def __init__(self, mesh, material, transform, shader):
        self.mesh = mesh
        self.material = material
        self.transform = transform
        self.shader = shader
        self.shader.use()
        self.model_matrix_location = glGetUniformLocation(self.shader.program, "model")
        self.min, self.max = self.mesh.compute_aabb()

    
    def world_aabb(self):
        world_min = self.min * self.transform.scale  + self.transform.position
        world_max = self.max * self.transform.scale  + self.transform.position
        return world_min, world_max

    def draw(self):
        self.shader.use()

        model = self.transform.get_model_matrix()
        glUniformMatrix4fv(self.model_matrix_location, 1, GL_FALSE, model)

        self.material.use()
        self.mesh.draw()

    def destroy(self):
        self.material.destroy()
        self.mesh.destroy()



