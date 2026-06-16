import pygame, sys
pygame.init()
surf = pygame.Surface((10,10), pygame.SRCALPHA)
color = (220,20,60)
alpha = 128
fade_color = (*color, alpha)
pygame.draw.circle(surf, fade_color, (5,5), 5)
print('draw ok')
pygame.quit()
