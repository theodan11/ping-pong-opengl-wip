import pygame as pg
from OpenGL.GL import *
from shader import Shader
from mesh import Mesh
from material import Material
import pyrr
import numpy as np
from camera import FpsCamera
from model_loader import ModelLoader
from game_object import GameObject
from transform import Transform
from text_to_tex import TextToTexture

class Game:
    def __init__(self, size):
        pg.init()
        self.screen = pg.display.set_mode(size, pg.OPENGL | pg.DOUBLEBUF)
        pg.display.set_caption("Ping Pong Game")
        pg.mouse.set_visible(False)
        pg.event.set_grab(True)
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_BLEND)
        glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

        self.clock = pg.time.Clock()
        self.fps = 60

        self.score = 0
        self.com_score = 0

        self.camera = FpsCamera(position= [-3.44,   7.50,   -0.15])
        self.camera.yaw = 0.023
        self.camera.pitch = -53.8424

        self.projection_matrix = pyrr.matrix44.create_perspective_projection(70, size[0]/ size[1], 0.1, 100, dtype=np.float32)
        self.ui_projection = pyrr.matrix44.create_orthogonal_projection(
                -1, 1,   # left, right
                -1, 1,   # bottom, top
                -1, 1,   # near, far
                dtype=np.float32
            )

        bat = ModelLoader('./bat.obj')
        batimage_png = pg.image.load('./texture/bat.png').convert_alpha()


        score_mesh = [
              -1,  0.9, 0, 0, 1, 0,0,1,
        -1,  1.0, 0, 0, 0, 0,0,1,
         1,  1.0, 0, 1, 0, 0,0,1,
         1,  0.9, 0, 1, 1, 0,0,1,
        ]

        indices =[0,1,2, 0,2,3]

        self.score_mesh = Mesh(score_mesh, indices)  
        self.text_texture = TextToTexture(f"score: {self.score} --- computer: {self.com_score} ")


        self.shader = Shader("./shader/vertex.shader", "./shader/fragment.shader")
        self.shader.use()

        self.bat = GameObject(Mesh(bat.vertices, bat.indices), Material(batimage_png), Transform(position=[0,0,-4.8], rotation=[0,0,89], scale=[0.5, 0.5, 0.5]), self.shader)
        self.bat_com = GameObject(Mesh(bat.vertices, bat.indices), Material(batimage_png), Transform(position=[0,0,4.2], rotation=[0,0,-89], scale=[0.5, 0.5, 0.5]), self.shader)
        self.view_matrix_location = glGetUniformLocation(self.shader.program, "view")

        glUniformMatrix4fv(glGetUniformLocation(self.shader.program, "projection"), 1, GL_FALSE, self.projection_matrix)


        image_png = pg.image.load('./texture/board.png').convert_alpha()
        self.texture_1 = Material(image_png)
        
        

        self.board = ModelLoader('./board.obj')
        self.ball = ModelLoader('./ball.obj')
        ball_img = pg.image.load("./texture/vector-football-soccer-ball-pattern.jpg").convert_alpha()
        # self.square = Mesh(cube, indices)
        self.board =  GameObject(Mesh(self.board.vertices, self.board.indices), self.texture_1, Transform(scale=[1,1,1.2]), self.shader)
        self.ball =  GameObject(Mesh(self.ball.vertices, self.ball.indices), Material(ball_img), Transform(position=[0,0,0], scale=[0.3,0.3,0.3], rotation=[0,0,0]), self.shader)
       

        glClearColor(0.2, 0.4, 0.2, 1.0)

        self.ball_speed_x = 4
        self.ball_speed_y = 4








        glUniform1i(glGetUniformLocation(self.shader.program, "diffuseTex"), 0)

        self.mainloop()

    def aabb(self, minA, minB, maxA, maxB):
        return (
            minA[0] <= maxB[0] and maxA[0] >= minB[0] and
            minA[1] <= maxB[1] and maxA[1] >= minB[1] and
            minA[2] <= maxB[2] and maxA[2] >= minB[2] 
        )

    def mainloop(self):
        running = True
        while running:
            for event in pg.event.get():
                if event.type == pg.QUIT or event.type ==  pg.KEYDOWN and event.key == pg.K_ESCAPE :
                    running = False
            delta_time = self.clock.tick(self.fps) / 1000
            self.shader.use()
            keys = pg.key.get_pressed()

            if(keys[pg.K_w]):
                self.bat.transform.position[0] += 2 * delta_time
                if(self.bat.transform.position[0]>2):
                    self.bat.transform.position[0] = 2
            if(keys[pg.K_s]):
                self.bat.transform.position[0] -= 2 * delta_time
                if(self.bat.transform.position[0]<-2):
                    self.bat.transform.position[0] = -2


            # if(keys[pg.K_a]):
            #     self.bat.transform.position[2] -= 0.8 * delta_time
            # if(keys[pg.K_d]):
            #     self.bat.transform.position[2] += 0.8 * delta_time
            if(keys[pg.K_q]):
                self.ball.transform.rotation[0] -= 180 * delta_time
            if(keys[pg.K_e]):
                self.ball.transform.rotation[0] += 180 * delta_time
            if(keys[pg.K_a]):
                self.ball.transform.rotation[2] -= 180 * delta_time
            if(keys[pg.K_d]):
                self.ball.transform.rotation[2] += 180 * delta_time
            if(keys[pg.K_r]):
                self.ball.transform.position = [0,0,0]
                self.ball_speed_x *= -1
                self.ball_speed_y *= -1
            # print(f"position: {self.ball.transform.position} - rotation {self.ball.transform.rotation}")

            ball_world_min, ball_world_max = self.ball.world_aabb()
            bat_world_min, bat_world_max = self.bat.world_aabb()
            bat_com_world_min, bat_com_world_max = self.bat_com.world_aabb()

            collision =  self.aabb(bat_world_min, ball_world_min, bat_world_max, ball_world_max)
            collision_com =  self.aabb(bat_com_world_min, ball_world_min, bat_com_world_max  ,ball_world_max)
            

            if self.ball.transform.position[0] >= 2.2 or self.ball.transform.position[0] <= -2.2:
                
                self.ball_speed_x *= -1
            elif collision_com:
                
               self.ball_speed_y = - abs(self.ball_speed_y)
               self.ball.transform.position[2] = bat_com_world_min[2] - 0.8
                
            elif self.ball.transform.position[2] >= 4.8:
                self.score+=1
                self.ball_speed_y *= -1
                self.ball.transform.position = [0,0,0]
                self.text_texture.update(f"score: {self.score} --- computer: {self.com_score} ")

            elif self.ball.transform.position[2] <= -4.8 :
                self.com_score+=1
                self.ball_speed_y *= -1
                self.ball.transform.position = [0,0,0]
                self.text_texture.update(f"score: {self.score} --- computer: {self.com_score} ")


            elif collision:
                self.ball_speed_y = abs(self.ball_speed_y)
                self.ball.transform.position[2] = bat_world_max[2] + 0.8
               
            

            if self.ball.transform.position[0] < 0:
                self.bat_com.transform.position[0] -= 1.5 * delta_time 
                if( self.bat_com.transform.position[0] <= -2):
                    self.bat_com.transform.position[0] = -2
                                    
            elif self.ball.transform.position[0] > 0:
                self.bat_com.transform.position[0] += 1.5 * delta_time
                if( self.bat_com.transform.position[0] >= 2):
                    self.bat_com.transform.position[0] =2

                
                

            print(f"score: {self.score} --- computer: {self.com_score} ")
            
            self.ball.transform.position[0] += self.ball_speed_x * delta_time
            self.ball.transform.rotation[1] += self.ball_speed_x * delta_time * 180

            self.ball.transform.position[2] += self.ball_speed_y * delta_time
            self.ball.transform.rotation[0] += -self.ball_speed_y * delta_time * 180
                
            xpos, ypos = pg.mouse.get_rel()
            # self.camera.process_keyboard(keys, delta_time)
            self.camera.process_mouse(xpos * delta_time, ypos * delta_time)

            glUniformMatrix4fv(self.view_matrix_location, 1, GL_FALSE, self.camera.get_view_matrix())
            # print(f"camera pos: {self.camera.position} - camera yaw {self.camera.yaw} - camera yaw {self.camera.pitch}")
            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)


            self.bat_com.draw()
            self.ball.draw()
            self.bat.draw()
            self.texture_1.use()
            self.board.draw()

            glDisable(GL_DEPTH_TEST)

            # --- UI projection ---
            glUniformMatrix4fv(
                glGetUniformLocation(self.shader.program, "projection"),
                1, GL_FALSE, self.ui_projection
            )

            # --- UI view = identity ---
            identity_view = pyrr.matrix44.create_identity(dtype=np.float32)
            glUniformMatrix4fv(
                self.view_matrix_location,
                1, GL_FALSE, identity_view
            )

            # --- draw score ---
            glBindTexture(GL_TEXTURE_2D, self.text_texture.tex)
            self.score_mesh.draw()

            # --- restore 3D ---
            glEnable(GL_DEPTH_TEST)

            glUniformMatrix4fv(
                glGetUniformLocation(self.shader.program, "projection"),
                1, GL_FALSE, self.projection_matrix
            )

            glUniformMatrix4fv(
                self.view_matrix_location,
                1, GL_FALSE, self.camera.get_view_matrix()
            )
            pg.display.flip()

       

        self.board.destroy()
        self.bat.destroy()
        self.bat_com.destroy()
        self.ball.destroy()
        self.texture_1.destroy()
        pg.quit()
        quit()

        
if __name__ == "__main__":
    game = Game((800, 600))
    game.mainloop()