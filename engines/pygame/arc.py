import math
import pygame
import pymunk
import numpy as np
from .particule import Particle

class Arc:

    def __init__(self, center, radius, angle_start_deg, angle_end_deg, space,
                 thickness=4, elasticity=1.0, friction=0, color=(200, 200, 200),enable_physics=True):
        
        self.radius = radius
        self.angle_start_deg = angle_start_deg
        self.angle_end_deg = angle_end_deg
        self.angle_start_rad = math.radians(angle_start_deg)
        self.angle_end_rad = math.radians(angle_end_deg)
        self.space = space
        self.center = center
        self.removed_index = []

        # Graphical Parameters 
        self.num_segments = 50 #max(10, int(self.radius / self.radius_div))
        self.thickness = thickness
        self.color = color
        self.enable_physics = enable_physics
        self.elasticity = elasticity
        self.friction = friction
        self.radius_div = 1
        if enable_physics:
            self.build_physics()

    def build_physics(self):
        if not hasattr(self, 'segment_status'):
            self.segment_status = [True] * self.num_segments
        self.body = pymunk.Body(body_type=pymunk.Body.KINEMATIC)
        self.body.position = self.center
        self.shapes = self._build_shapes()

        self.space.add(self.body, *self.shapes)

        self.enable_physics = True


    def _get_point_on_arc(self, angle_rad):
    
        x = self.radius * math.cos(angle_rad)
        y = self.radius * math.sin(angle_rad)
        return pymunk.Vec2d(x, y)

    def _build_shapes(self):

        shapes_list = []
        points = []

        angle_range = self.angle_end_rad - self.angle_start_rad
        
        for i in range(self.num_segments + 1):
            angle = self.angle_start_rad + (angle_range * i / self.num_segments)
            points.append(self._get_point_on_arc(angle))

        for i in range(self.num_segments):
            if self.segment_status[i] == True:
                start_point = points[i]
                end_point = points[i+1]
                segment = pymunk.Segment(self.body, start_point, end_point, self.thickness)
                segment.collision_type = 2
                segment.friction = self.friction
                segment.elasticity = self.elasticity
                shapes_list.append(segment)
            else:
                shapes_list.append(None)

        return shapes_list

    def draw(self, ecran):
        if not self.enable_physics:
            angle_range = self.angle_end_rad - self.angle_start_rad
            points = []
            for i in range(self.num_segments + 1):
                angle = self.angle_start_rad + (angle_range * i / self.num_segments)
                points.append(self._get_point_on_arc(angle))
            
            for i in range(self.num_segments):
                p1 = points[i]
                p2 = points[i+1]
                pygame.draw.line(ecran, self.color, self.center - p1, self.center - p2, self.thickness)
        else:
            for segment in self.shapes:
                if segment is not None:
                    p1 = self.body.local_to_world(segment.a)
                    p2 = self.body.local_to_world(segment.b)
                    pygame.draw.line(ecran, self.color, p1, p2, self.thickness)

    def _rotate(self, angle_degrees):
        self.angle_start_deg = self.angle_start_deg + angle_degrees % (2*math.pi )
        self.angle_end_deg = self.angle_end_deg + angle_degrees % (2*math.pi )
        self.angle_start_rad = math.radians(self.angle_start_deg)
        self.angle_end_rad = math.radians(self.angle_end_deg)
        if self.enable_physics:
            self.body.angle += math.radians(angle_degrees)
    
    def set_radius(self, new_radius):
        self.radius = new_radius

        if self.enable_physics:
            for shape in self.shapes:
                if shape is not None:
                    self.space.remove(shape)
            
            self.shapes = self._build_shapes()
            
            valid_shapes = [s for s in self.shapes if s is not None]
            self.space.add(*valid_shapes)
        
    
    def destroy_segment(self, index):
        if self.enable_physics:
            segment = self.shapes[index]
            if segment is not None:
                self.space.remove(segment)
                self.shapes[index] = None
                self.segment_status[index] = False
        

    def update_arc(self, rot_speed = 1, red_radius=1):
        self._rotate(rot_speed)
        self.set_radius(self.radius - red_radius)
        

    def destroy(self, particle_list=None):

        if particle_list is not None:
            particle_count = 60
            
            for i in range(particle_count):
                speed = np.random.uniform(-100, 100)
                angle = (i / particle_count) * 2 * math.pi + np.random.uniform(-0.1, 0.1)
                
                p_x = self.center[0] + self.radius * math.cos(angle) + np.random.uniform(-1, 1)
                p_y = self.center[1] + self.radius * math.sin(angle) + np.random.uniform(-1, 1)
                
                p = Particle(position=(p_x, p_y), color=self.color)
                
                p.vx = math.cos(angle) * speed
                p.vy = math.sin(angle) * speed
                
                particle_list.append(p)

        self.space.remove(self.body)
        for shape in self.shapes:
                if shape is not None:
                    self.space.remove(shape)