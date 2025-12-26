import pygame
import random
import math
import pymunk
import colorsys


class Ball:
    def __init__(self, position, radius,space,initial_velocity=(0, 0), mass=100, ):

        # Look
        self.hue = 0 
        self.color = (255, 0, 0)
        self.ligne_color = (255, 0, 0)
        self.radius = radius

        # Physics
        moment = pymunk.moment_for_circle(mass, 0, self.radius, (0, 0))
        self.body = pymunk.Body(mass, moment)
        self.body.position = pymunk.Vec2d(position[0], position[1])
        self.body.velocity = pymunk.Vec2d(initial_velocity[0], initial_velocity[1])
        self.shape = pymunk.Circle(self.body, self.radius)
        self.shape.elasticity = 1.001
        self.shape.friction = 0.0
        self.space = space
        self.shape.collision_type = 1
        self.space.add(self.body, self.shape)

        self.show_rotation = False

    def update_color(self):
        self.hue += 0.01 
        
        if self.hue > 1:
            self.hue -= 1

        r, g, b = colorsys.hsv_to_rgb(self.hue, 1, 1)
        
        self.color = (int(r * 255), int(g * 255), int(b * 255))        


    def draw(self, ecran):
        self.update_color()
        pos_x = int(self.body.position.x)
        pos_y = int(self.body.position.y)
        pygame.draw.circle(ecran, self.color, (pos_x, pos_y), self.radius)
        
        if self.show_rotation:
            end_x = pos_x + self.radius * math.cos(self.body.angle)
            end_y = pos_y + self.radius * math.sin(self.body.angle)
            pygame.draw.line(ecran, self.ligne_color, (pos_x, pos_y), (int(end_x), int(end_y)), 2)

    def rotate(self, angle_degrees):
        self.body.angle += math.radians(angle_degrees)

    def dist_to(self, point):
        return math.sqrt((self.body.position.x - point[0]) ** 2 + (self.body.position.y - point[1]) ** 2)