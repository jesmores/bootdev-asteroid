import pygame
import random
from constants import *

from circleshape import CircleShape

# Asteroid class inheriting from CircleShape
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        split_angle = random.uniform(20, 50)
        vel_a = self.velocity.rotate(split_angle) * ASTEROID_SPLIT_SPEED_SCALE
        vel_b = self.velocity.rotate(-split_angle) * ASTEROID_SPLIT_SPEED_SCALE
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        # dont make the radius too small
        if new_radius < ASTEROID_MIN_RADIUS / 2:
            new_radius = ASTEROID_MIN_RADIUS / 2
        # split into two smaller asteroids
        child_a = Asteroid(self.position.x, self.position.y, new_radius)
        child_a.velocity = vel_a
        child_b = Asteroid(self.position.x, self.position.y, new_radius)
        child_b.velocity = vel_b


    def draw(self, screen):
        pygame.draw.circle(screen, "gray", self.position, self.radius, width=2)
        
    def update(self, dt):
        self.position += self.velocity * dt