"""
Estado de Menu Principal
"""

import pygame
from enum import Enum
from typing import Optional, Callable


class MenuOption(Enum):
    PLAY = 0
    CHARACTER_CREATION = 1
    SETTINGS = 2
    EXIT = 3


class MenuState:
    def __init__(self, assets, state_manager, on_state_change: Optional[Callable] = None):
        self.assets = assets
        self.state_manager = state_manager
        self.on_state_change = on_state_change
        
        self.selected_option = MenuOption.PLAY
        self.menu_options = [
            MenuOption.PLAY,
            MenuOption.CHARACTER_CREATION,
            MenuOption.SETTINGS,
            MenuOption.EXIT
        ]
        
        # Animações
        self.fire_timer = 0
        self.embers = []
        self.glow_intensity = 0
        self.glow_direction = 1
        
        # Partículas de fogo
        from src.systems.particle_system import ParticleSystem
        self.particle_system = ParticleSystem(500)
    
    def handle_input(self, events):
        """Processa entrada do usuário"""
        from src.states.state_manager import GameState
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    idx = self.menu_options.index(self.selected_option)
                    idx = (idx - 1) % len(self.menu_options)
                    self.selected_option = self.menu_options[idx]
                
                elif event.key == pygame.K_DOWN:
                    idx = self.menu_options.index(self.selected_option)
                    idx = (idx + 1) % len(self.menu_options)
                    self.selected_option = self.menu_options[idx]
                
                elif event.key == pygame.K_RETURN:
                    if self.selected_option == MenuOption.PLAY:
                        if self.on_state_change:
                            self.on_state_change(GameState.CUTSCENE)
                    elif self.selected_option == MenuOption.CHARACTER_CREATION:
                        if self.on_state_change:
                            self.on_state_change(GameState.CHARACTER_CREATION)
                    elif self.selected_option == MenuOption.SETTINGS:
                        if self.on_state_change:
                            self.on_state_change(GameState.SETTINGS)
                    elif self.selected_option == MenuOption.EXIT:
                        return 'exit'
                
                elif event.key == pygame.K_ESCAPE:
                    return 'exit'
    
    def update(self, dt: float):
        """Atualiza o estado do menu"""
        import random
        import math
        from config import SCREEN_WIDTH, SCREEN_HEIGHT
        
        # Emitir partículas de fogo em movimento
        self.fire_timer += dt
        if self.fire_timer > 0.05:
            x = random.uniform(0, SCREEN_WIDTH)
            y = SCREEN_HEIGHT + 20
            self.particle_system.emit(x, y, 2, 'fire')
            self.fire_timer = 0
        
        # Atualizar sistema de partículas
        self.particle_system.update(dt)
        
        # Animar brilho
        self.glow_intensity += 0.02 * self.glow_direction
        if self.glow_intensity >= 1.0 or self.glow_intensity <= 0.0:
            self.glow_direction *= -1
            self.glow_intensity = max(0, min(1, self.glow_intensity))
    
    def draw(self, surface: pygame.Surface):
        """Desenha o menu"""
        from config import (
            COLOR_BLACK, COLOR_DARK_RED, COLOR_RED, COLOR_WHITE,
            COLOR_GOLD, SCREEN_WIDTH, SCREEN_HEIGHT
        )
        
        # Fundo
        surface.fill(COLOR_BLACK)
        
        # Gradiente de fundo (simulado com retângulos)
        for i in range(SCREEN_HEIGHT):
            alpha = int(50 * (1 - i / SCREEN_HEIGHT))
            color = tuple(min(255, c + alpha) for c in COLOR_BLACK)
        
        # Desenhar partículas de fogo
        self.particle_system.draw(surface)
        
        # Título
        title_font = self.assets.get_font('title')
        title_text = title_font.render("KINGDOM OF SHADOWS", True, COLOR_RED)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        surface.blit(title_text, title_rect)
        
        # Subtítulo
        subtitle_font = self.assets.get_font('small')
        subtitle_text = subtitle_font.render("A Medieval Dark Fantasy Adventure", True, COLOR_GOLD)
        subtitle_rect = subtitle_text.get_rect(center=(SCREEN_WIDTH // 2, 150))
        surface.blit(subtitle_text, subtitle_rect)
        
        # Menu de opções
        menu_y = 300
        for i, option in enumerate(self.menu_options):
            option_name = option.name.replace('_', ' ')
            
            # Cor diferente para opção selecionada
            if option == self.selected_option:
                color = COLOR_RED
                # Brilho ao redor
                glow_surface = pygame.Surface((250, 60), pygame.SRCALPHA)
                glow_alpha = int(50 * self.glow_intensity)
                pygame.draw.rect(glow_surface, (*COLOR_DARK_RED, glow_alpha), (0, 0, 250, 60))
                glow_rect = glow_surface.get_rect(center=(SCREEN_WIDTH // 2, menu_y + i * 70))
                surface.blit(glow_surface, glow_rect)
            else:
                color = COLOR_WHITE
            
            # Desenhar texto da opção
            option_font = self.assets.get_font('large')
            option_text = option_font.render(option_name, True, color)
            option_rect = option_text.get_rect(center=(SCREEN_WIDTH // 2, menu_y + i * 70))
            surface.blit(option_text, option_rect)
        
        # Instruções
        instructions_font = self.assets.get_font('small')
        instructions_text = instructions_font.render("UP/DOWN: Navigate | ENTER: Select | ESC: Exit", 
                                                    True, COLOR_GOLD)
        instructions_rect = instructions_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        surface.blit(instructions_text, instructions_rect)
