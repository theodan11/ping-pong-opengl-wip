import numpy as np
import pyrr


class Transform:
    def __init__(self, position = [0,0,0], rotation = [0,0,0], scale=[1,1,1]):
        self.position = np.array(position, dtype = np.float32)
        self.rotation = np.array(rotation, dtype = np.float32)
        self.scale = np.array(scale, dtype = np.float32)


    def get_model_matrix(self):
        model = pyrr.matrix44.create_identity(dtype=np.float32)
        model = pyrr.matrix44.multiply(m1=model, m2=pyrr.matrix44.create_from_scale(self.scale, dtype=np.float32))
        model = pyrr.matrix44.multiply(m1=model, m2=pyrr.matrix44.create_from_eulers(np.radians(self.rotation), dtype=np.float32))
        model = pyrr.matrix44.multiply(m1=model, m2=pyrr.matrix44.create_from_translation(self.position, dtype=np.float32))

        return model