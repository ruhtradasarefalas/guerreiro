import pygame
from src.game import Game

pygame.init()
try:
    game = Game()
    print('Game initialized successfully')
except Exception as e:
    print('Error during initialization:', e)
finally:
    pygame.quit()
