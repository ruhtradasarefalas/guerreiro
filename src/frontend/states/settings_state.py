"""
Estado de Configurações
"""

import pygame
from typing import Optional, Callable


class SettingsState:
    def __init__(self, assets, state_manager, on_state_change: Optional[Callable] = None):
        self.assets = assets
        self.state_manager = state_manager
        self.on_state_change = on_state_change
        
        self.settings = {
            'difficulty': ['Easy', 'Normal', 'Hard', 'Nightmare'],
            'volume': 70,
            'show_subtitles': True,
            'language': ['Português', 'English'],
        }
        
        self.selected_option = 0
        self.options = ['Difficulty', 'Volume', 'Subtitles', 'Language']
        self.current_difficulty = 1  # Normal
        self.current_language = 0  # Português
    
    def handle_input(self, events):
        """Processa entrada do usuário"""
        from src.frontend.states.state_manager import GameState
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_option = (self.selected_option - 1) % len(self.options)
                
                elif event.key == pygame.K_DOWN:
                    self.selected_option = (self.selected_option + 1) % len(self.options)
                
                elif event.key == pygame.K_LEFT:
                    if self.selected_option == 0:  # Difficulty
                        self.current_difficulty = (self.current_difficulty - 1) % len(self.settings['difficulty'])
                    elif self.selected_option == 1:  # Volume
                        self.settings['volume'] = max(0, self.settings['volume'] - 10)
                    elif self.selected_option == 3:  # Language
                        self.current_language = (self.current_language - 1) % len(self.settings['language'])
                
                elif event.key == pygame.K_RIGHT:
                    if self.selected_option == 0:  # Difficulty
                        self.current_difficulty = (self.current_difficulty + 1) % len(self.settings['difficulty'])
                    elif self.selected_option == 1:  # Volume
                        self.settings['volume'] = min(100, self.settings['volume'] + 10)
                    elif self.selected_option == 3:  # Language
                        self.current_language = (self.current_language + 1) % len(self.settings['language'])
                
                elif event.key == pygame.K_SPACE:
                    if self.selected_option == 2:  # Subtitles
                        self.settings['show_subtitles'] = not self.settings['show_subtitles']
                
                elif event.key == pygame.K_RETURN:
                    self.state_manager.set_data('settings', self.settings)
                    if self.on_state_change:
                        self.on_state_change(GameState.MENU)
                
                elif event.key == pygame.K_ESCAPE:
                    if self.on_state_change:
                        self.on_state_change(GameState.MENU)
    
    def update(self, dt: float):
        """Atualiza o estado"""
        pass
    
    def draw(self, surface: pygame.Surface):
        """Desenha o estado de configurações"""
        from config import (
            COLOR_BLACK, COLOR_DARK_RED, COLOR_RED, COLOR_WHITE,
            COLOR_GOLD, SCREEN_WIDTH, SCREEN_HEIGHT
        )
        
        surface.fill(COLOR_BLACK)
        
        # Título
        title_text = self.assets.create_text_surface("SETTINGS", 'title', COLOR_RED)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 50))
        surface.blit(title_text, title_rect)
        
        # Opções
        options_y = 200
        for i, option_name in enumerate(self.options):
            color = COLOR_RED if i == self.selected_option else COLOR_WHITE
            
            option_text = self.assets.create_text_surface(option_name, 'large', color)
            option_rect = option_text.get_rect(center=(SCREEN_WIDTH // 2 - 200, options_y + i * 80))
            surface.blit(option_text, option_rect)
            
            # Valores
            if i == 0:  # Difficulty
                value_text = self.settings['difficulty'][self.current_difficulty]
                value_color = COLOR_GOLD
            elif i == 1:  # Volume
                value_text = f"{self.settings['volume']}%"
                value_color = COLOR_GOLD
            elif i == 2:  # Subtitles
                value_text = "ON" if self.settings['show_subtitles'] else "OFF"
                value_color = COLOR_GOLD
            elif i == 3:  # Language
                value_text = self.settings['language'][self.current_language]
                value_color = COLOR_GOLD
            
            value_surface = self.assets.create_text_surface(value_text, 'large', value_color)
            value_rect = value_surface.get_rect(center=(SCREEN_WIDTH // 2 + 200, options_y + i * 80))
            surface.blit(value_surface, value_rect)
        
        # Instruções
        instructions_text = self.assets.create_text_surface(
            "UP/DOWN: Navigate | LEFT/RIGHT: Change | SPACE: Toggle | ENTER: Save | ESC: Back",
            'small', COLOR_GOLD
        )
        instructions_rect = instructions_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 50))
        surface.blit(instructions_text, instructions_rect)
