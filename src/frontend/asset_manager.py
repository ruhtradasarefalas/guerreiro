"""
Gerenciador de Assets - Controla sprites, fontes e sons
"""

import pygame
import os
from typing import Dict, Optional

class AssetManager:
    def __init__(self):
        self.sprites: Dict[str, pygame.Surface] = {}
        self.fonts: Dict[str, pygame.font.Font] = {}
        self.sounds: Dict[str, pygame.mixer.Sound] = {}
        self.music: Dict[str, str] = {}
        # Load custom UI images (generated assets)
        self._load_custom_images()
        self._load_fonts()
        self._create_placeholder_sprites()
        
        
    
    def _load_custom_images(self):
        """Load generated images placed in src/frontend/assets"""
        import os
        asset_dir = os.path.join(os.path.dirname(__file__), "assets")
        # Ensure the assets directory exists
        if not os.path.isdir(asset_dir):
            return
        # Mapping of keys to filenames
        mapping = {
            "castle_bg": "castle_background.png",
            "realm_banner": "realm_banner.png",
            "knight_sprite": "knight_sprite.png",
            "menu_background": "menu_background.png",
            "menu_cursor": "menu_cursor.png"
        }
        for key, filename in mapping.items():
            path = os.path.join(asset_dir, filename)
            if os.path.isfile(path):
                try:
                    self.sprites[key] = pygame.image.load(path).convert_alpha()
                except Exception as e:
                    print(f"Failed to load {path}: {e}")

    def _load_fonts(self):
        """Carrega fontes do sistema"""
        try:
            self.fonts['title'] = pygame.font.SysFont('arial', 72, bold=True)
            self.fonts['large'] = pygame.font.SysFont('arial', 48, bold=True)
            self.fonts['medium'] = pygame.font.SysFont('arial', 32, bold=True)
            self.fonts['small'] = pygame.font.SysFont('arial', 24)
            self.fonts['tiny'] = pygame.font.SysFont('arial', 16)
        except:
            # Fallback para fonte padrão
            self.fonts['title'] = pygame.font.Font(None, 72)
            self.fonts['large'] = pygame.font.Font(None, 48)
            self.fonts['medium'] = pygame.font.Font(None, 32)
            self.fonts['small'] = pygame.font.Font(None, 24)
            self.fonts['tiny'] = pygame.font.Font(None, 16)
    
    def _create_placeholder_sprites(self):
        """Cria sprites placeholder para demonstração"""
        from config import (
            COLOR_DARK_RED, COLOR_RED, COLOR_GREY, COLOR_SILVER,
            COLOR_BLACK, COLOR_WHITE, COLOR_GOLD, SCREEN_WIDTH, SCREEN_HEIGHT
        )
        
        # Knight placeholder
        knight_surf = pygame.Surface((32, 64), pygame.SRCALPHA)
        pygame.draw.rect(knight_surf, COLOR_DARK_RED, (8, 0, 16, 16))  # Helmet
        pygame.draw.rect(knight_surf, COLOR_SILVER, (4, 16, 24, 32))   # Armor
        pygame.draw.rect(knight_surf, COLOR_DARK_RED, (2, 48, 28, 16)) # Legs
        self.sprites['knight'] = knight_surf
        
        # Enemy dragon placeholder
        dragon_surf = pygame.Surface((64, 64), pygame.SRCALPHA)
        pygame.draw.ellipse(dragon_surf, COLOR_RED, (16, 24, 32, 24))  # Body
        pygame.draw.polygon(dragon_surf, COLOR_DARK_RED, [(48, 32), (60, 20), (60, 44)])  # Head
        self.sprites['dragon'] = dragon_surf
        
        # Procedural castle background
        castle_bg = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        castle_bg.fill(COLOR_BLACK)
        # Simple castle towers
        tower_color = (100, 100, 120)
        for i in range(3):
            x = 200 + i * 300
            pygame.draw.rect(castle_bg, tower_color, (x, SCREEN_HEIGHT - 300, 100, 300))
            # battlements
            for b in range(5):
                pygame.draw.rect(castle_bg, tower_color, (x + b * 20, SCREEN_HEIGHT - 320, 15, 20))
        self.sprites['castle_bg'] = castle_bg
        
        # Realm banner
        banner = pygame.Surface((400, 100), pygame.SRCALPHA)
        banner.fill((30, 30, 60))
        pygame.draw.rect(banner, (200, 180, 50), banner.get_rect(), 4)
        self.sprites['realm_banner'] = banner
        
        # Knight sprite (reuse existing placeholder but larger)
        knight_large = pygame.transform.scale(self.sprites.get('knight', pygame.Surface((32, 64))), (64, 128))
        self.sprites['knight_sprite'] = knight_large
        
        # Fire particle
        fire_surf = pygame.Surface((16, 16), pygame.SRCALPHA)
        pygame.draw.circle(fire_surf, COLOR_RED, (8, 8), 6)
        pygame.draw.circle(fire_surf, COLOR_GOLD, (8, 8), 3)
        self.sprites['fire_particle'] = fire_surf
        
        # Procedural menu background (fallback)
        if 'menu_background' not in self.sprites:
            bg = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            # simple dark gradient
            for y in range(SCREEN_HEIGHT):
                alpha = int(150 * (1 - y / SCREEN_HEIGHT))
                color = (10, 10, 30, alpha)
                pygame.draw.line(bg, color, (0, y), (SCREEN_WIDTH, y))
            self.sprites['menu_background'] = bg

        # Procedural menu cursor (simple sword shape)
        if 'menu_cursor' not in self.sprites:
            cursor = pygame.Surface((32, 32), pygame.SRCALPHA)
            # sword body
            pygame.draw.rect(cursor, COLOR_DARK_RED, (14, 4, 4, 20))
            # tip
            pygame.draw.polygon(cursor, COLOR_RED, [(12, 4), (20, 4), (16, 0)])
            self.sprites['menu_cursor'] = cursor

        
        # Health bar background
        hp_bg = pygame.Surface((200, 20))
        hp_bg.fill(COLOR_BLACK)
        pygame.draw.rect(hp_bg, COLOR_GREY, hp_bg.get_rect(), 1)
        self.sprites['hp_bar_bg'] = hp_bg
        
        # Health bar fill
        hp_fill = pygame.Surface((200, 20))
        hp_fill.fill(COLOR_RED)
        self.sprites['hp_bar_fill'] = hp_fill
        
        # Armor pieces for character creation
        self._create_armor_sprites()
        self._create_ui_sprites()
    
    def _create_armor_sprites(self):
        """Cria sprites de armaduras"""
        from config import COLOR_SILVER, COLOR_DARK_RED, COLOR_GREY, COLOR_GOLD, COLOR_RED
        
        # Helmets
        helmet_types = ['helmet_basic', 'helmet_horned', 'helmet_crowned']
        for i, helmet_name in enumerate(helmet_types):
            surf = pygame.Surface((16, 16), pygame.SRCALPHA)
            pygame.draw.rect(surf, COLOR_SILVER, (2, 2, 12, 10))
            if i == 1:  # Horned
                pygame.draw.polygon(surf, COLOR_GREY, [(4, 2), (3, 0), (2, 2)])
                pygame.draw.polygon(surf, COLOR_GREY, [(12, 2), (13, 0), (14, 2)])
            elif i == 2:  # Crowned
                pygame.draw.polygon(surf, COLOR_GOLD, [(3, 0), (8, -2), (13, 0)])
            self.sprites[helmet_name] = surf
        
        # Armor types
        armor_types = ['armor_light', 'armor_medium', 'armor_heavy']
        armor_colors = [COLOR_GREY, COLOR_SILVER, (50, 50, 50)]
        for armor_name, color in zip(armor_types, armor_colors):
            surf = pygame.Surface((20, 24), pygame.SRCALPHA)
            pygame.draw.rect(surf, color, (2, 0, 16, 24))
            pygame.draw.rect(surf, COLOR_SILVER, (2, 0, 16, 24), 1)
            self.sprites[armor_name] = surf
        
        # Shields
        shield_types = ['shield_round', 'shield_kite', 'shield_tower']
        for i, shield_name in enumerate(shield_types):
            surf = pygame.Surface((20, 24), pygame.SRCALPHA)
            if i == 0:  # Round
                pygame.draw.circle(surf, COLOR_SILVER, (10, 12), 8)
                pygame.draw.circle(surf, COLOR_RED, (10, 12), 4)
            elif i == 1:  # Kite
                pygame.draw.polygon(surf, COLOR_SILVER, [(10, 0), (18, 8), (10, 20), (2, 8)])
                pygame.draw.polygon(surf, COLOR_RED, [(10, 2), (16, 8), (10, 18), (4, 8)])
            else:  # Tower
                pygame.draw.rect(surf, COLOR_SILVER, (4, 0, 12, 24))
                pygame.draw.rect(surf, COLOR_RED, (6, 4, 8, 16))
            self.sprites[shield_name] = surf
        
        # Capes
        cape_types = ['cape_short', 'cape_long']
        for i, cape_name in enumerate(cape_types):
            surf = pygame.Surface((24, 16), pygame.SRCALPHA)
            pygame.draw.polygon(surf, COLOR_DARK_RED, [(0, 0), (12, 12), (24, 0)])
            if i == 1:  # Long cape
                pygame.draw.polygon(surf, COLOR_RED, [(0, 8), (12, 16), (24, 8)])
            self.sprites[cape_name] = surf
        
        # Boots
        boots_types = ['boots_simple', 'boots_armored']
        for i, boot_name in enumerate(boots_types):
            surf = pygame.Surface((18, 12), pygame.SRCALPHA)
            pygame.draw.rect(surf, COLOR_DARK_RED, (2, 0, 7, 12))
            pygame.draw.rect(surf, COLOR_DARK_RED, (9, 0, 7, 12))
            if i == 1:  # Armored
                pygame.draw.rect(surf, COLOR_SILVER, (2, 0, 7, 12), 1)
                pygame.draw.rect(surf, COLOR_SILVER, (9, 0, 7, 12), 1)
            self.sprites[boot_name] = surf
        
        # Gloves
        glove_types = ['gloves_leather', 'gloves_metal']
        for i, glove_name in enumerate(glove_types):
            surf = pygame.Surface((20, 12), pygame.SRCALPHA)
            color = COLOR_DARK_RED if i == 0 else COLOR_SILVER
            pygame.draw.rect(surf, color, (0, 4, 10, 8))
            pygame.draw.rect(surf, color, (10, 4, 10, 8))
            self.sprites[glove_name] = surf
    
    def _create_ui_sprites(self):
        """Cria elementos de UI"""
        from config import COLOR_RED, COLOR_DARK_RED, COLOR_WHITE, COLOR_GREY, COLOR_GOLD
        
        # Mana bar
        mana_fill = pygame.Surface((200, 20))
        mana_fill.fill(COLOR_GOLD)
        self.sprites['mana_bar_fill'] = mana_fill
        
        # Stamina bar
        stamina_fill = pygame.Surface((200, 20))
        stamina_fill.fill(COLOR_GREY)
        self.sprites['stamina_bar_fill'] = stamina_fill
    
    def get_sprite(self, name: str) -> Optional[pygame.Surface]:
        """Retorna um sprite pelo nome"""
        return self.sprites.get(name)

    def get_image(self, name: str) -> Optional[pygame.Surface]:
        """Alias for get_sprite for compatibility"""
        return self.get_sprite(name)
    
    def get_font(self, size: str = 'medium') -> pygame.font.Font:
        """Retorna uma fonte"""
        return self.fonts.get(size, self.fonts['medium'])
    
    def create_text_surface(self, text: str, font_size: str = 'medium', 
                           color=(255, 255, 255)) -> pygame.Surface:
        """Cria uma superfície com texto"""
        font = self.get_font(font_size)
        return font.render(text, True, color)
    
    def create_scaled_sprite(self, name: str, scale: float) -> Optional[pygame.Surface]:
        """Retorna um sprite escalado"""
        sprite = self.get_sprite(name)
        if sprite:
            new_size = (int(sprite.get_width() * scale), int(sprite.get_height() * scale))
            return pygame.transform.scale(sprite, new_size)
        return None
