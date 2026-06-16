"""
Estado de Criação de Personagem
"""

import pygame
from typing import Optional, Callable, Dict, List


class CharacterClass:
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description


class CharacterCreationState:
    def __init__(self, assets, state_manager, on_state_change: Optional[Callable] = None):
        self.assets = assets
        self.state_manager = state_manager
        self.on_state_change = on_state_change
        
        # Categorias de personalização
        self.customization_options = {
            'helmet': ['helmet_basic', 'helmet_horned', 'helmet_crowned'],
            'armor': ['armor_light', 'armor_medium', 'armor_heavy'],
            'shield': ['shield_round', 'shield_kite', 'shield_tower'],
            'cape': ['cape_short', 'cape_long'],
            'boots': ['boots_simple', 'boots_armored'],
            'gloves': ['gloves_leather', 'gloves_metal'],
        }
        
        # Seleções atuais
        self.current_selections: Dict[str, int] = {
            'helmet': 0,
            'armor': 1,
            'shield': 1,
            'cape': 1,
            'boots': 0,
            'gloves': 0,
        }
        
        self.selected_category = 'helmet'
        self.category_order = list(self.customization_options.keys())
        
        # Nome do personagem
        self.character_name = "Knight"
        self.name_input_active = False
    
    def handle_input(self, events):
        """Processa entrada do usuário"""
        from src.frontend.states.state_manager import GameState
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if self.name_input_active:
                    if event.key == pygame.K_RETURN:
                        self.name_input_active = False
                    elif event.key == pygame.K_BACKSPACE:
                        self.character_name = self.character_name[:-1]
                    elif event.key == pygame.K_ESCAPE:
                        self.name_input_active = False
                    elif len(self.character_name) < 20:
                        if event.unicode.isprintable():
                            self.character_name += event.unicode
                
                else:
                    if event.key == pygame.K_LEFT:
                        idx = self.category_order.index(self.selected_category)
                        idx = (idx - 1) % len(self.category_order)
                        self.selected_category = self.category_order[idx]
                    
                    elif event.key == pygame.K_RIGHT:
                        idx = self.category_order.index(self.selected_category)
                        idx = (idx + 1) % len(self.category_order)
                        self.selected_category = self.category_order[idx]
                    
                    elif event.key == pygame.K_UP:
                        category = self.selected_category
                        self.current_selections[category] = (
                            self.current_selections[category] - 1
                        ) % len(self.customization_options[category])
                    
                    elif event.key == pygame.K_DOWN:
                        category = self.selected_category
                        self.current_selections[category] = (
                            self.current_selections[category] + 1
                        ) % len(self.customization_options[category])
                    
                    elif event.key == pygame.K_n:
                        self.name_input_active = True
                    
                    elif event.key == pygame.K_RETURN:
                        # Confirmar criação
                        self.state_manager.set_data('player_character', {
                            'name': self.character_name,
                            'equipment': self.current_selections.copy()
                        })
                        if self.on_state_change:
                            self.on_state_change(GameState.GAMEPLAY)
                    
                    elif event.key == pygame.K_ESCAPE:
                        if self.on_state_change:
                            self.on_state_change(GameState.MENU)
    
    def update(self, dt: float):
        """Atualiza o estado"""
        pass
    
    def draw(self, surface: pygame.Surface):
        """Desenha o estado de criação de personagem"""
        from config import (
            COLOR_BLACK, COLOR_DARK_RED, COLOR_RED, COLOR_WHITE,
            COLOR_GOLD, SCREEN_WIDTH, SCREEN_HEIGHT
        )
        
        surface.fill(COLOR_BLACK)
        
        # Título
        title_font = self.assets.get_font('large')
        title_text = title_font.render("CHARACTER CREATION", True, COLOR_RED)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 30))
        surface.blit(title_text, title_rect)
        
        # Nome do personagem
        name_label_text = self.assets.create_text_surface("Knight Name (Press 'N' to edit):", 'small', COLOR_GOLD)
        surface.blit(name_label_text, (50, 80))
        
        name_box_rect = pygame.Rect(50, 110, 300, 40)
        pygame.draw.rect(surface, COLOR_DARK_RED, name_box_rect, 2)
        
        if self.name_input_active:
            name_color = COLOR_RED
            name_text = self.assets.create_text_surface(self.character_name + "_", 'medium', name_color)
        else:
            name_color = COLOR_WHITE
            name_text = self.assets.create_text_surface(self.character_name, 'medium', name_color)
        
        surface.blit(name_text, (name_box_rect.x + 10, name_box_rect.y + 5))
        
        # Visualização do personagem
        preview_x = SCREEN_WIDTH // 2
        preview_y = 250
        
        # Desenhar preview do personagem
        knight_base = self.assets.get_sprite('knight')
        if knight_base:
            knight_preview = pygame.transform.scale(knight_base, (64, 128))
            surface.blit(knight_preview, (preview_x - 32, preview_y - 64))
        
        # Equipo do personagem (renderizar em camadas)
        for item_type in ['helmet', 'armor', 'cape', 'shield', 'boots', 'gloves']:
            item_name = self.customization_options[item_type][self.current_selections[item_type]]
            item_sprite = self.assets.get_sprite(item_name)
            if item_sprite:
                item_scaled = pygame.transform.scale(item_sprite, (int(item_sprite.get_width() * 2), 
                                                                    int(item_sprite.get_height() * 2)))
                surface.blit(item_scaled, (preview_x - item_scaled.get_width() // 2, preview_y - 64))
        
        # Opções de customização
        options_x = 50
        options_y = 400
        options_title = self.assets.create_text_surface("Equipment (LEFT/RIGHT to change category, UP/DOWN to select)", 
                                                       'small', COLOR_GOLD)
        surface.blit(options_title, (options_x, options_y - 30))
        
        for i, category in enumerate(self.category_order):
            category_name = category.upper()
            current_item = self.customization_options[category][self.current_selections[category]]
            
            if category == self.selected_category:
                color = COLOR_RED
            else:
                color = COLOR_WHITE
            
            category_text = self.assets.create_text_surface(f"{category_name}: {current_item.replace('_', ' ')}", 
                                                           'small', color)
            surface.blit(category_text, (options_x, options_y + i * 30))
        
        # Instruções
        instructions_y = SCREEN_HEIGHT - 50
        instructions_text = self.assets.create_text_surface(
            "ENTER: Confirm | ESC: Back | N: Edit Name", 'small', COLOR_GOLD
        )
        instructions_rect = instructions_text.get_rect(center=(SCREEN_WIDTH // 2, instructions_y))
        surface.blit(instructions_text, instructions_rect)
