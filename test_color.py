import pygame, sys
pygame.init()
surf = pygame.Surface((10,10), pygame.SRCALPHA)
color = (220,20,60)
alpha = 128
col = pygame.Color(color[0], color[1], color[2], alpha)
pygame.draw.circle(surf, col, (5,5), 5)
print('draw ok')
pygame.quit()
