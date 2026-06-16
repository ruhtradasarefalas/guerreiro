"""
Estado de Cutscene (Introdução Cinematográfica)
"""

import pygame
import math
import random
from typing import Optional, Callable


class CutsceneScene:
    def __init__(self, name: str, duration: float):
        self.name = name
        self.duration = duration
        self.time_elapsed = 0
    
    def update(self, dt: float):
        self.time_elapsed += dt
    
    def is_complete(self) -> bool:
        return self.time_elapsed >= self.duration
    
    def get_progress(self) -> float:
        return min(1.0, self.time_elapsed / self.duration)


class CutsceneState:
    def __init__(self, assets, state_manager, on_state_change: Optional[Callable] = None):
        self.assets = assets
        self.state_manager = state_manager
        self.on_state_change = on_state_change
        
        # Cenas da cutscene
        self.scenes = [
            CutsceneScene("castle", 3.0),
            CutsceneScene("forest", 3.0),
            CutsceneScene("sword", 3.0),
            CutsceneScene("dragon", 3.0),
            CutsceneScene("knight", 4.0),
        ]
        
        self.current_scene_idx = 0
        self.total_time = 0
        
        # Partículas
        from src.frontend.systems.particle_system import ParticleSystem
        self.particle_system = ParticleSystem(1000)
        
        # Fade in/out
        self.fade_alpha = 255
        self.fade_direction = -1  # -1 para fade in, 1 para fade out
        self.fade_speed = 0.3
    
    def handle_input(self, events):
        """Processa entrada do usuário"""
        from src.frontend.states.state_manager import GameState
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key in [pygame.K_ESCAPE, pygame.K_SPACE]:
                    if self.on_state_change:
                        self.on_state_change(GameState.GAMEPLAY)
    
    def update(self, dt: float):
        """Atualiza o estado da cutscene"""
        import random
        from config import SCREEN_WIDTH, SCREEN_HEIGHT
        
        self.total_time += dt
        
        # Atualizar cena atual
        current_scene = self.scenes[self.current_scene_idx]
        current_scene.update(dt)
        
        # Se a cena terminou, ir para a próxima
        if current_scene.is_complete():
            self.current_scene_idx += 1
            if self.current_scene_idx >= len(self.scenes):
                # Cutscene completa
                from src.frontend.states.state_manager import GameState
                if self.on_state_change:
                    self.on_state_change(GameState.GAMEPLAY)
        
        # Emitir partículas
        if random.random() < 0.1:
            x = random.uniform(0, SCREEN_WIDTH)
            y = random.uniform(0, SCREEN_HEIGHT)
            self.particle_system.emit(x, y, 1, random.choice(['fire', 'ash']))
        
        self.particle_system.update(dt)
        
        # Fade in/out
        if self.fade_direction == -1 and self.fade_alpha > 0:
            self.fade_alpha -= self.fade_speed
        elif self.fade_direction == 1 and self.fade_alpha < 255:
            self.fade_alpha += self.fade_speed
    
    def draw_scene(self, surface: pygame.Surface, scene_name: str, progress: float):
        """Desenha a cena específica"""
        from config import (
            COLOR_BLACK, COLOR_RED, COLOR_DARK_RED, COLOR_GOLD,
            COLOR_WHITE, SCREEN_WIDTH, SCREEN_HEIGHT
        )
        
        surface.fill(COLOR_BLACK)
        
        if scene_name == "castle":
            # Castelo em ruínas
            castle_x = int(SCREEN_WIDTH // 2 * (1 + 0.5 * progress))
            castle_y = SCREEN_HEIGHT // 3
            
            # Desenhar castelo simplificado
            pygame.draw.rect(surface, COLOR_DARK_RED, (castle_x - 100, castle_y, 200, 200))
            pygame.draw.polygon(surface, COLOR_RED, 
                              [(castle_x - 100, castle_y), (castle_x - 60, castle_y - 50), 
                               (castle_x - 20, castle_y)])
            pygame.draw.polygon(surface, COLOR_RED,
                              [(castle_x + 20, castle_y), (castle_x + 60, castle_y - 50),
                               (castle_x + 100, castle_y)])
            
            # Torre
            pygame.draw.rect(surface, COLOR_DARK_RED, (castle_x + 80, castle_y - 80, 40, 160))
            
            title_text = self.assets.create_text_surface("A kingdom shrouded in darkness...", 
                                                        'large', COLOR_RED)
        
        elif scene_name == "forest":
            # Floresta com neblina
            for i in range(5):
                x = int((SCREEN_WIDTH // 4) * (1 + i))
                pygame.draw.polygon(surface, COLOR_DARK_RED, 
                                  [(x, SCREEN_HEIGHT), (x - 30, SCREEN_HEIGHT - 100), (x + 30, SCREEN_HEIGHT - 100)])
            
            title_text = self.assets.create_text_surface("Cursed forests await...", 
                                                        'large', COLOR_RED)
        
        elif scene_name == "sword":
            # Espada fincada
            sword_x = SCREEN_WIDTH // 2
            sword_y = SCREEN_HEIGHT // 2
            
            pygame.draw.line(surface, COLOR_WHITE, (sword_x, sword_y - 80), 
                           (sword_x, sword_y + 40), 3)
            pygame.draw.rect(surface, COLOR_GOLD, (sword_x - 30, sword_y + 40, 60, 30))
            
            title_text = self.assets.create_text_surface("A blade of hope stands alone", 
                                                        'large', COLOR_RED)
        
        elif scene_name == "dragon":
            # Dragão voando
            dragon_x = int(SCREEN_WIDTH * progress)
            dragon_y = SCREEN_HEIGHT // 3 - int(50 * math.sin(self.total_time * 2))
            
            dragon = self.assets.get_sprite('dragon')
            if dragon:
                dragon_scaled = pygame.transform.scale(dragon, (128, 128))
                surface.blit(dragon_scaled, (dragon_x - 64, dragon_y - 64))
            
            title_text = self.assets.create_text_surface("Ancient evil soars...", 
                                                        'large', COLOR_RED)
        
        elif scene_name == "knight":
            # Cavaleiro observando
            knight_x = SCREEN_WIDTH // 2
            knight_y = SCREEN_HEIGHT * 0.6
            
            knight = self.assets.get_sprite('knight')
            if knight:
                knight_scaled = pygame.transform.scale(knight, (64, 128))
                surface.blit(knight_scaled, (knight_x - 32, knight_y - 128))
            
            # Lua vermelha
            moon_x = int(SCREEN_WIDTH * 0.8)
            moon_y = int(SCREEN_HEIGHT * 0.3)
            pygame.draw.circle(surface, COLOR_RED, (moon_x, moon_y), 50)
            
            title_text = self.assets.create_text_surface("But a knight rises to challenge the darkness...", 
                                                        'large', COLOR_RED)
        
        else:
            title_text = self.assets.create_text_surface("Kingdom of Shadows", 
                                                        'large', COLOR_RED)
        
        # Desenhar texto central
        title_rect = title_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 100))
        surface.blit(title_text, title_rect)
    
    def draw(self, surface: pygame.Surface):
        """Desenha o estado da cutscene"""
        from config import COLOR_BLACK, COLOR_RED, COLOR_WHITE, SCREEN_WIDTH, SCREEN_HEIGHT
        
        current_scene = self.scenes[self.current_scene_idx]
        scene_name = current_scene.name
        progress = current_scene.get_progress()
        
        # Desenhar cena
        self.draw_scene(surface, scene_name, progress)
        
        # Partículas
        self.particle_system.draw(surface)
        
        # Fade
        if self.fade_alpha > 0:
            fade_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            fade_surface.set_alpha(int(self.fade_alpha))
            fade_surface.fill(COLOR_BLACK)
            surface.blit(fade_surface, (0, 0))
        
        # Texto central da quote
        if current_scene.is_complete() and self.current_scene_idx == len(self.scenes) - 1:
            quote_text = self.assets.create_text_surface(
                '"The blade carries steel, but honor carries the blow."',
                'large', COLOR_RED
            )
            quote_rect = quote_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            surface.blit(quote_text, quote_rect)
        
        # Skip prompt
        skip_text = self.assets.create_text_surface("SPACE/ESC: Skip", 'small', COLOR_WHITE)
        skip_rect = skip_text.get_rect(bottomright=(SCREEN_WIDTH - 20, SCREEN_HEIGHT - 20))
        surface.blit(skip_text, skip_rect)
