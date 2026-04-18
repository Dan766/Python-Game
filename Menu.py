import pygame
import sys
import random

pygame.init()

screen_width = 1000
screen_height = 800
screen = pygame.display.set_mode([screen_width, screen_height])
pygame.display.set_caption("SpaceCraft")

WHITE  = (255, 255, 255)
YELLOW = (255, 220,   0)
CYAN   = (  0, 200, 255)
DARK   = (  5,  10,  40)

font_title = pygame.font.Font(None, 100)
font_sub   = pygame.font.Font(None, 40)
font_hint  = pygame.font.Font(None, 30)

random.seed(99)
stars = [(random.randrange(screen_width), random.randrange(screen_height)) for _ in range(150)]

clock = pygame.time.Clock()
done  = False

while not done:
    screen.fill(DARK)
    for sx, sy in stars:
        pygame.draw.circle(screen, WHITE, (sx, sy), 1)

    title = font_title.render("SPACECRAFT", True, CYAN)
    screen.blit(title, [screen_width // 2 - title.get_width() // 2, 200])

    sub = font_sub.render("Space Shooter", True, WHITE)
    screen.blit(sub, [screen_width // 2 - sub.get_width() // 2, 330])

    hint = font_hint.render("Press any key to begin", True, YELLOW)
    screen.blit(hint, [screen_width // 2 - hint.get_width() // 2, 500])

    controls = font_hint.render("Move: Mouse   Shoot: Left Click   Keys 1-4: Switch Weapon", True, WHITE)
    screen.blit(controls, [screen_width // 2 - controls.get_width() // 2, 580])

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            done = True

    pygame.display.flip()
    clock.tick(30)
