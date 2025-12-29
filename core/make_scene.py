import pygame as pg
import numpy as np


class PygameSceneClip:
    def __init__(self, scene_cls, fps=60, resolution=(1080, 1920), **scene_kwargs):
        self.duration = None
        self.fps = fps
        self.resolution = resolution

        pg.init()
        self.screen = pg.Surface(resolution)

        self.scene = scene_cls(resolution=resolution, **scene_kwargs)
    
        self.dt = 1.0 / fps
        self.time_acc = 0.0

    def make_frame(self, t):
        while self.time_acc < t:
            self.scene.update(self.dt)
            self.time_acc += self.dt

        self.scene.draw(self.screen)

        frame = pg.surfarray.array3d(self.screen)
        frame = np.transpose(frame, (1, 0, 2))
        self.duration = self.scene.duration
        return frame
    
    def get_audio_events(self):
        return self.scene.audio_events
    


    def close(self):
        pg.quit()
