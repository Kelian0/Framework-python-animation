import pygame as pg
import numpy as np
from .ball import Ball
from .particule import Particle
from .arc import Arc
import pymunk
import pymunk.pygame_util


#===============================================================================
class BallArcScene:
    def __init__(self, nb_arcs=20, resolution=(1080, 1920),seed=1000):
        self.finished = False
        self.resolution = resolution
        self.center = (self.resolution[0] // 2, self.resolution[1] // 2)
        self.space = pymunk.Space()
        self.space.gravity = (0.0, 1800.0)
        self.space.on_collision(1, 2, begin=self._collision)

        # CREATION OF THE OBJECTS
        np.random.seed(seed)
        self.ball = Ball(position=self.center, radius=self.resolution[0]//50,space=self.space,initial_velocity=np.random.uniform(-600, 600, 2), mass=200)
        self.arcs = []
        self.particles = []

        for i in range(nb_arcs):
            R = self.resolution[0] //2
            r = R - i * R//((nb_arcs+5))
            self.arcs.append(
                Arc(center = self.center, radius = r, angle_start_deg = 0, angle_end_deg = 360, space = self.space, enable_physics=False)
            )
        
        self.arcs[-1].build_physics()

        # SOUND 
        # offline mode
        self.audio_events = []
        self.current_time = 0.0

        # real time
        pg.mixer.init()
        try:
            self.sound_hit = pg.mixer.Sound("assets/audio/fx/hitHurt.wav")
            self.sound_explode = pg.mixer.Sound("assets/audio/fx/explosion.wav")
            self.sound_hit.set_volume(0.5)
            self.sound_explode.set_volume(0.7)
        except FileNotFoundError:
            print("No sound file found")
            self.sound_hit = None
            self.sound_explode = None

    def update(self, dt):
        self.current_time += dt
        self.space.step(dt)


        for arc in self.arcs:
            arc.update_arc(rot_speed=1, red_radius=0.0)

        if self.arcs != []:
            if self.ball.dist_to(self.center) > self.arcs[-1].radius:
                self.arcs[-1].destroy(self.particles)
                if self.sound_explode:
                    self.audio_events.append((self.current_time, "explode"))
                self.arcs.pop()

                if self.arcs != []:
                    self.arcs[-1].build_physics()
        else:
            self.finished = True

        for particle in self.particles[:]:
            particle.update(dt)
            if particle.lifetime <= 0:
                self.particles.remove(particle)
    
    def duration(self):
        return self.current_time


    def draw(self, screen):
        screen.fill((0, 0, 0))
        for arc in self.arcs:
            arc.draw(screen)

        self.ball.draw(screen)

        for particle in self.particles:
            particle.draw(screen)

    def _collision(self, arbiter, space, data):
        # ball_shape = arbiter.shapes[0]
        # arc_segment_shape = arbiter.shapes[1]
        
        arc_segment_shape = arbiter.shapes[1]
        


        if self.arcs and self.arcs[-1].shapes:
            try:
                if self.sound_hit:
                    self.audio_events.append((self.current_time, "hit"))

                index = self.arcs[-1].shapes.index(arc_segment_shape)
                
                contact_point = arbiter.contact_point_set.points[0].point_a
                
                for _ in range(10):
                    p = Particle(position=(contact_point.x, contact_point.y), color=self.arcs[-1].color)
                    
                    self.particles.append(p)

                self.arcs[-1].destroy_segment(index)
            except ValueError:
                pass

        return True 



#===============================================================================
def rendur_scene(scene, screen, fps, max_duration = 60):
    frames = []
    dt = 1.0 / fps
    max_frames = int(max_duration * fps)

    for _ in range(max_frames):
        scene.update(dt)
        scene.draw(screen)
        frames.append(screen.copy())

        if scene.finished:
            break

    return frames





# ===============================================================================
if __name__ == "__main__":
    pg.init()
    screen = pg.display.set_mode((1080//2, 1920//2))
    pg.display.set_caption("Ball–Arc Test")

    clock = pg.time.Clock()
    scene = BallArcScene(nb_arcs=5, resolution=(1080//2, 1920//2),seed=1)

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
