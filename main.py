import pygame
from constants import *

def main():
    pygame.init()
    
    # initialize the screen
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # time management
    py_clock = pygame.time.Clock()
    dt = 0.0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        screen.fill((0, 0, 0))
        pygame.display.flip()
        dt = py_clock.tick(60) / 1000.0

if __name__ == "__main__":
    main()
