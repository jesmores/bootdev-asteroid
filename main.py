import pygame
from constants import *

from player import Player

def main():
    pygame.init()
    
    # initialize the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # time management
    py_clock = pygame.time.Clock()
    dt = 0.0
    
    player =  Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill((0, 0, 0))

        # draw game components
        player.update(dt)
        player.draw(screen)

        pygame.display.flip()
        dt = py_clock.tick(60) / 1000.0

if __name__ == "__main__":
    main()
