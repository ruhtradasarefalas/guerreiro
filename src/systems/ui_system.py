"""
Sistema de UI - Interface do Jogo
"""

import pygame


class HealthBar:
    def __init__(self, x: int, y: int, width: int, height: int):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
    
    def draw(self, surface: pygame.Surface, current: int, max_value: int, 
            bar_color: tuple, bg_color: tuple = (50, 50, 50)):
        """Desenha uma barra de recurso"""
        from config import COLOR_DARK_GREY
        
        # Fundo
        bg_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(surface, COLOR_DARK_GREY, bg_rect)
        pygame.draw.rect(surface, bar_color, bg_rect, 2)
        
        # Preenchimento
        fill_width = int((current / max_value) * self.width) if max_value > 0 else 0
        fill_rect = pygame.Rect(self.x, self.y, fill_width, self.height)
        pygame.draw.rect(surface, bar_color, fill_rect)
        
        # Texto
        font = pygame.font.SysFont('arial', 12)
        text = font.render(f"{current}/{max_value}", True, (255, 255, 255))
        text_rect = text.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))
        surface.blit(text, text_rect)


class GameUI:
    def __init__(self, assets):
        self.assets = assets
        
        # Barras de vida, stamina e mana
        self.health_bar = HealthBar(20, 20, 200, 30)
        self.stamina_bar = HealthBar(20, 60, 200, 20)
        self.mana_bar = HealthBar(20, 90, 200, 20)
        
        # Minimap
        self.minimap_rect = pygame.Rect(1280 - 220, 20, 200, 150)
    
    def draw(self, surface: pygame.Surface, player, enemies: list = None):
        """Desenha a interface do jogo"""
        from config import COLOR_RED, COLOR_GREY, COLOR_GOLD, SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE
        
        # Barras de recursos
        self.health_bar.draw(surface, player.health, player.max_health, COLOR_RED)
        self.stamina_bar.draw(surface, int(player.stamina), player.max_stamina, COLOR_GREY)
        self.mana_bar.draw(surface, int(player.mana), player.max_mana, COLOR_GOLD)
        
        # Informações do jogador
        info_font = self.assets.get_font('tiny')
        
        # Nível e Experiência
        level_text = info_font.render(f"Level: {player.level} | XP: {player.experience}", True, COLOR_WHITE)
        surface.blit(level_text, (20, 120))
        
        # Ouro
        gold_text = info_font.render(f"Gold: {player.gold}", True, COLOR_GOLD)
        surface.blit(gold_text, (20, 140))
        
        # Arma equipada
        weapon_text = info_font.render(f"Weapon: {player.equipped_weapon.upper()}", True, COLOR_WHITE)
        surface.blit(weapon_text, (20, 160))
        
        # Minimap
        self._draw_minimap(surface, player, enemies)
        
        # Instruções
        instructions = info_font.render("A/D: Move | W: Jump | SPACE: Attack | E: Dodge | ESC: Menu", 
                                       True, COLOR_WHITE)
        instructions_rect = instructions.get_rect(bottomcenter=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 10))
        surface.blit(instructions, instructions_rect)
    
    def _draw_minimap(self, surface: pygame.Surface, player, enemies: list = None):
        """Desenha o minimap"""
        from config import COLOR_DARK_GREY, COLOR_WHITE, COLOR_RED
        
        # Fundo do minimap
        pygame.draw.rect(surface, COLOR_DARK_GREY, self.minimap_rect)
        pygame.draw.rect(surface, COLOR_WHITE, self.minimap_rect, 2)
        
        # Escala do minimap (1 pixel = 16 unidades do jogo)
        scale = 0.1
        
        # Desenhar limites do mapa
        map_width, map_height = 3200, 800
        map_width_mini = map_width * scale
        map_height_mini = map_height * scale
        
        pygame.draw.rect(surface, COLOR_WHITE, 
                        (self.minimap_rect.x, self.minimap_rect.y, 
                         map_width_mini, map_height_mini), 1)
        
        # Desenhar jogador
        player_x = self.minimap_rect.x + player.x * scale
        player_y = self.minimap_rect.y + player.y * scale
        pygame.draw.circle(surface, COLOR_WHITE, (int(player_x), int(player_y)), 3)
        
        # Desenhar inimigos
        if enemies:
            for enemy in enemies:
                if not enemy.alive:
                    continue
                enemy_x = self.minimap_rect.x + enemy.x * scale
                enemy_y = self.minimap_rect.y + enemy.y * scale
                pygame.draw.circle(surface, COLOR_RED, (int(enemy_x), int(enemy_y)), 2)


class PauseMenu:
    def __init__(self, assets):
        self.assets = assets
        self.selected_option = 0
        self.options = ['Resume', 'Settings', 'Main Menu']
    
    def handle_input(self, events):
        """Processa entrada do pausa"""
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.selected_option = (self.selected_option - 1) % len(self.options)
                elif event.key == pygame.K_DOWN:
                    self.selected_option = (self.selected_option + 1) % len(self.options)
                elif event.key == pygame.K_RETURN:
                    return self.options[self.selected_option]
                elif event.key == pygame.K_ESCAPE:
                    return 'Resume'
        return None
    
    def draw(self, surface: pygame.Surface):
        """Desenha o menu de pausa"""
        from config import COLOR_BLACK, COLOR_RED, COLOR_WHITE, SCREEN_WIDTH, SCREEN_HEIGHT
        
        # Overlay semi-transparente
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(COLOR_BLACK)
        surface.blit(overlay, (0, 0))
        
        # Título
        title_text = self.assets.create_text_surface("PAUSED", 'title', COLOR_RED)
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, 100))
        surface.blit(title_text, title_rect)
        
        # Opções
        for i, option in enumerate(self.options):
            color = COLOR_RED if i == self.selected_option else COLOR_WHITE
            option_text = self.assets.create_text_surface(option, 'large', color)
            option_rect = option_text.get_rect(center=(SCREEN_WIDTH // 2, 300 + i * 80))
            surface.blit(option_text, option_rect)
