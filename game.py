import pygame

SIZE = 500, 200
GRAY = (0, 0, 0)
WHITE = (255, 255, 255)

pygame.init()
gameWindow = pygame.display.set_mode(SIZE)
rect1 = pygame.Rect(50, 60, 20, 80)
rect2 = pygame.Rect(430, 60, 20, 80)
ball = pygame.Rect(240, 90, 20, 20)