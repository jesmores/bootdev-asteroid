import pygame
from constants import *

from circleshape import CircleShape

# Player class inheriting from CircleShape
class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.shot_cooldown = 0.0
    
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def shoot(self):
        # player cannot shoot if cooldown is active
        if self.shot_cooldown > 0:
            return
        # spawn a shot at the player's position
        shot = Shot(*self.position)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        # activate shot cooldown
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN
    
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def draw(self, screen):
        tri = self.triangle()
        pygame.draw.polygon(screen, "white", tri, width=2)

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()
        # Update shot cooldown
        if self.shot_cooldown > 0:
            self.shot_cooldown -= dt
            if self.shot_cooldown < 0:
                self.shot_cooldown = 0

# Shot class for player bullets
class Shot(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.lifetime = 0.0
    
    def draw(self, screen):
        pygame.draw.circle(screen, "yellow", self.position, self.radius, width=2)
    
    def update(self, dt):
        self.position += self.velocity * dt
        self.lifetime += dt