import pyrr 
import pygame as pg
import numpy as np
from OpenGL.GL import *



class FpsCamera:
    def __init__(self, position = [0, 0, -4]):
        self.position = np.array(position, dtype=np.float32)
        self.front = np.array([0, 0, -1], dtype=np.float32)
        self.up = np.array([0, 1, 0], dtype=np.float32)

        self.right = np.cross(self.front, self.up)
        self.right /= np.linalg.norm(self.right)

        self.yaw = 90
        self.pitch = 0.0

        self.speed = 2
        self.sensitivity = 0.8


    def process_keyboard(self, keys, delta_time):
        velocity = self.speed * delta_time

        if(keys[pg.K_a]):
            self.position -= self.right * velocity
        if(keys[pg.K_d]):
            self.position += self.right * velocity
        if(keys[pg.K_w]):
            self.position += self.front * velocity
        if(keys[pg.K_s]):
            self.position -= self.front * velocity


    def process_mouse(self, xpos, ypos):
        self.yaw += xpos * self.sensitivity
        self.pitch -= ypos * self.sensitivity
        self.pitch = max(-89, min(89, self.pitch))

        

    def get_view_matrix(self):
        direction = np.array([
            np.cos(np.radians(self.yaw)) * np.cos(np.radians(self.pitch)),
            np.sin(np.radians(self.pitch)),
            np.sin(np.radians(self.yaw)) * np.cos(np.radians(self.pitch))
        ], dtype=np.float32)

        self.front = direction
        self.front /= np.linalg.norm(direction)

        self.right = np.cross(self.front, self.up)
        self.right /= np.linalg.norm(self.right)
        target = self.position + self.front
        view = pyrr.matrix44.create_look_at(self.position, target, self.up, dtype = np.float32)
        return view