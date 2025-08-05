import pygame
import os
from pygame.locals import *
pygame.init()

WIDTH = 900
HEIGHT = 850

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.update()
ground_scroll = 0
scroll_speed = 1

Backround = pygame.image.load("images/flappy_backround.png")
ground = pygame.image.load("images/flapply_ground.png")
pipes = pygame.image.load("images/Flappy_pipe.png")
flappy1 = pygame.image.load("images/Flappy_bird_1.png")
#flappy2 = pygame.image.load("image/Flappy_bird1.png")
Backround_image1 = pygame.transform.scale(Backround,(900,850))

Running = True

while Running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            Running = False
    screen.blit(Backround_image1,(0,0))
    screen.blit(ground,(ground_scroll,800))
    ground_scroll -= scroll_speed
    if abs(ground_scroll) > 30:
        ground_scroll = 0
    pygame.display.update()