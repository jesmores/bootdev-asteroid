import pygame
from constants import *

from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
    pygame.init()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    
    # initialize the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # time management
    py_clock = pygame.time.Clock()
    dt = 0.0
    
    asteroid_field = AsteroidField()
    player_instance =  Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill((0, 0, 0))

        updatable.update(dt)

        for sprite in drawable:
            sprite.draw(screen)
        
        # Check for collisions between player and asteroids
        for asteroid in asteroids:
            if player_instance.collides_with(asteroid):
                print("Game over!")
                pygame.quit()
                return

        pygame.display.flip()

        dt = py_clock.tick(60) / 1000.0

if __name__ == "__main__":
    main()
