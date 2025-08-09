import pygame
from constants import *

from player import Player, Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField

def main():
    pygame.init()
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    
    # initialize the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # time management
    py_clock = pygame.time.Clock()
    dt = 0.0
    
    asteroid_field = AsteroidField() # this creates all the asteroids
    player_instance =  Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        glob_keys = pygame.key.get_pressed()
        if glob_keys[pygame.K_ESCAPE]:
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
        
        # shot management
        for shot in shots:
            # check collision with asteroids
            for asteroid in asteroids:
                if shot.collides_with(asteroid):
                    shot.kill()
                    asteroid.split()
            # check if shot lifetime exceeded
            if shot.lifetime > SHOT_MAX_LIFETIME:
                shot.kill()


        pygame.display.flip()

        dt = py_clock.tick(60) / 1000.0

if __name__ == "__main__":
    main()
