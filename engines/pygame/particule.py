import pygame
import random
import colorsys

class Particle:
    def __init__(self, position, color = (200, 200, 200)):
        self.x, self.y = position # of the left top corner
        self.width, self.height = 2,2
        self.color = color
        
        self.lifetime = random.uniform(0.5, 1.0)
        
        self.vx = random.uniform(-300, 300)
        self.vy = random.uniform(-300, 300)
        
        self.size = random.randint(0, 6)

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
                
        self.lifetime -= dt
        
        if self.lifetime < 0.3:
            self.size -= 10 * dt

    def draw(self, screen):
        if self.size > 0:
            rect = pygame.Rect(self.x, self.y, self.width + self.size, self.height  + self.size)
            pygame.draw.rect(screen, self.color, rect)