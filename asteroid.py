import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, (255,255,255), self.position, self.radius, width=2)
    
    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        split_angle = random.uniform(20, 50)
        split_r = self.radius - ASTEROID_MIN_RADIUS
        split_asteroid1 = Asteroid(self.position.x, self.position.y, split_r)
        split_asteroid2 = Asteroid(self.position.x, self.position.y, split_r)
        split_asteroid1.velocity = self.velocity.rotate(split_angle) * 1.2
        split_asteroid2.velocity = self.velocity.rotate(-split_angle) * 1.2