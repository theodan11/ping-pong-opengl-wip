import numpy as np

class ModelLoader:
    def __init__(self, path):
        self.positions = []
        self.texcoords = []
        self.normals = []

        self.vertices = []
        self.indices = []
        self.index_counter = 0

        self.unique_vertices = {}

        self.load_model(path)


    def load_model(self,  model_path: str):
        try:
            with open(model_path, 'r') as file:
                for line in file:
                    line = line.strip()

                    if not line or line.startswith('#'):
                        continue

                    parts = line.split()

                    if(parts[0] == 'v'):
                        self.positions.append(list(map(float, parts[1:])))

                    elif(parts[0] == 'vt'):
                        self.texcoords.append(list(map(float, parts[1:])))

                    elif(parts[0] == 'vn'):
                        self.normals.append(list(map(float, parts[1:])))
                    
                    elif(parts[0] == 'f'):
                        face = parts[1:]

                        # f 83/121/5 87/128/5 88/2/5 84/1/5
                        # f 82/120/5 90/119/5 89/118/5 81/117/5
                        # f 84/1/5 92/60/5 91/122/5 83/121/5

                        for i in range(1 ,len(face) - 1):
                            triangle = [face[0], face[i], face[i+1]]
                            for vert in triangle:
                                v_idx, vt_idx, vn_idx =  None, None, None
                                vert = vert.split('/')

                                v_idx = int(vert[0]) - 1

                                if(len(vert)>1 and vert[1]):
                                    vt_idx = int(vert[1]) - 1

                                if(len(vert) > 2 and vert[2]):
                                    vn_idx = int(vert[2]) - 1

                                key = (v_idx, vt_idx, vn_idx)
                                if key not in self.unique_vertices:
                                    px, py, pz = self.positions[v_idx]

                                    if vt_idx is not None:
                                        u, v = self.texcoords[vt_idx]
                                    else:
                                        u, v = 0.0, 0.0

                                    if vn_idx is not None:
                                        nx, ny, nz = self.normals[vn_idx]
                                    else:
                                        nx, ny, nz = 0.0, 0.0, 0.0
                                    
                                    self.vertices.extend([px, py, pz, u, v, nx, ny, nz])
                                    self.unique_vertices[key] = self.index_counter
                                    self.indices.append(self.index_counter)
                                    self.index_counter += 1 
                                    
                                else:
                                    self.indices.append(self.unique_vertices[key])

            return (
                            np.array(self.vertices, dtype=np.float32),
                            np.array(self.indices, dtype=np.uint32)
                        )            





        except FileNotFoundError:
            print(f"Model couldn't be loaded: {model_path}")