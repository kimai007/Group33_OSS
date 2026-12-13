import pygame
import detect_lines

def make_game(height, width, mask):
    pygame.init()

    screen = pygame.display.set_mode((height, width))
    pygame.display.set_caption("test-Pacman")

    running = True

    while running == True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((0, 0, 0))

        for y in range(height):
            for x in range(width):
                if mask[y, x] == 255:
                    pygame.draw.rect(screen, (0, 0, 255), (x, y, 1, 1))

        pygame.display.flip()

    pygame.quit()

height, width, mask = detect_lines.dtc_lines()
make_game(height, width, mask)