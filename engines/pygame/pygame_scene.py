import pygame as pg
import numpy as np
from ball import Ball
from arc import Arc
import pymunk
import pymunk.pygame_util


#===============================================================================
class BallArcScene:
    def __init__(self, nb_arcs=20, resolution=(1080, 1920),seed=1000):
        self.resolution = resolution
        self.center = (self.resolution[0] // 2, self.resolution[1] // 2)
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 900.0)
        self.space.on_collision(1, 2, begin=self._collision)

        # CREATION OF THE OBJECTS
        np.random.seed(seed)
        self.ball = Ball(position=self.center, radius=self.resolution[0]//50,space=self.space,initial_velocity=np.random.uniform(-20,20,2), mass=200)
        self.arcs = []

        for i in range(nb_arcs):
            R = self.resolution[0] //2
            r = R - i * R//((nb_arcs))
            self.arcs.append(
                Arc(center = self.center, radius = r, angle_start_deg = 0, angle_end_deg = 360, space = self.space, enable_physics=False)
            )
        
        self.arcs[-1].build_physics()

    def update(self, dt):
        self.space.step(dt)


        for arc in self.arcs:
            arc.update_arc(rot_speed=1, red_radius=0.0)

        if self.arcs != []:
            if self.ball.dist_to(self.center) > self.arcs[-1].radius:
                self.arcs[-1].destroy()
                self.arcs.pop()
                if self.arcs != []:
                    self.arcs[-1].build_physics()


    def draw(self, screen):
        screen.fill((0, 0, 0))
        for arc in self.arcs:
            arc.draw(screen)

        self.ball.draw(screen)

    def _collision(self, arbiter, space, data):
        # ball_shape = arbiter.shapes[0]
        # arc_segment_shape = arbiter.shapes[1]
        arc_segment_shape = arbiter.shapes[1]
        index = self.arcs[-1].shapes.index(arc_segment_shape)
        self.arcs[-1].destroy_segment(index)

        return True 



#===============================================================================
def rendur_scene(scene, screen, duration, fps):
    frames = []
    dt = 1.0 / fps

    for _ in range(int(duration * fps)):
        scene.update(dt)
        scene.draw(screen)
        frames.append(screen.copy())

    return frames





# ===============================================================================
if __name__ == "__main__":
    pg.init()
    screen = pg.display.set_mode((1080//2, 1920//2))
    pg.display.set_caption("Ball–Arc Test")

    clock = pg.time.Clock()
    scene = BallArcScene(nb_arcs=10, resolution=(1080//2, 1920//2))

    draw_options = pymunk.pygame_util.DrawOptions(screen)

    running = True
    while running:
        dt = clock.tick(60) / 1000.0

        for event in pg.event.get():
            if event.type == pg.QUIT:
                running = False

        scene.update(dt)
        scene.draw(screen)
        pg.display.flip()

    pg.quit()
