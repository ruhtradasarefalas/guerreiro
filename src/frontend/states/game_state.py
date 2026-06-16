"""
Estado de Gameplay Principal
"""

import pygame
import random
import math
from typing import Optional, Callable, List


class GameplayState:
    def __init__(self, assets, state_manager, on_state_change: Optional[Callable] = None):
        self.assets = assets
        self.state_manager = state_manager
        self.on_state_change = on_state_change
        
        # Importar sistemas necessários
        from src.backend.systems.entity_system import Player, Enemy
        from src.frontend.systems.ui_system import GameUI, PauseMenu
        from src.frontend.systems.particle_system import ParticleSystem
        from src.backend.systems.npc_system import NPCManager
        from src.backend.systems.combat_system import CombatSystem
        from src.backend.systems.quest_system import QuestManager
        
        # Inicializar jogador
        self.player = Player(1000, 300, assets)
        
        # Inimigos
        self.enemies: List[Enemy] = []
        self._spawn_enemies()
        
        # UI
        self.ui = GameUI(assets)
        self.pause_menu = PauseMenu(assets)
        self.is_paused = False
        
        # Câmera
        self.camera_x = 0
        self.camera_y = 0
        
        # Partículas
        self.particle_system = ParticleSystem(500)
        
        # Sistemas
        self.npc_manager = NPCManager(assets)
        self.combat_system = CombatSystem(assets)
        self.quest_manager = QuestManager()
        
        # Mapa
        self.map_width = 3200
        self.map_height = 800
        self.platforms = self._create_platforms()
        
        # Recursos do jogo
        self.elapsed_time = 0
        self.day_night_cycle = 0  # 0-1
    
    def _create_platforms(self) -> List[pygame.Rect]:
        """Cria plataformas no mapa"""
        platforms = []
        # Chão principal
        platforms.append(pygame.Rect(0, 600, self.map_width, 200))
        # Plataformas flutuantes
        platforms.append(pygame.Rect(400, 450, 200, 30))
        platforms.append(pygame.Rect(800, 350, 200, 30))
        platforms.append(pygame.Rect(1200, 400, 200, 30))
        platforms.append(pygame.Rect(1600, 300, 200, 30))
        platforms.append(pygame.Rect(2000, 400, 200, 30))
        platforms.append(pygame.Rect(2400, 350, 200, 30))
        return platforms
    
    def _spawn_enemies(self):
        """Cria inimigos no mapa"""
        from src.backend.systems.entity_system import Enemy
        
        self.enemies = [
            Enemy(600, 300, 'dragon', self.assets),
            Enemy(1400, 300, 'dragon', self.assets),
            Enemy(2000, 300, 'dragon', self.assets),
            Enemy(2600, 300, 'dragon', self.assets),
        ]
    
    def handle_input(self, events):
        """Processa entrada do usuário"""
        from src.frontend.states.state_manager import GameState
        
        if self.is_paused:
            result = self.pause_menu.handle_input(events)
            if result == 'Resume':
                self.is_paused = False
            elif result == 'Settings':
                if self.on_state_change:
                    self.on_state_change(GameState.SETTINGS)
            elif result == 'Main Menu':
                if self.on_state_change:
                    self.on_state_change(GameState.MENU)
        else:
            keys = pygame.key.get_pressed()
            self.player.handle_input(keys, events)
            
            # Processar input de NPCs
            self.npc_manager.update(self.player, events)
            
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.is_paused = True
    
    def update(self, dt: float):
        """Atualiza o estado do jogo"""
        if self.is_paused:
            return
        
        # Atualizar jogador
        self.player.update(dt, self.platforms)
        
        # Atualizar inimigos
        for enemy in self.enemies:
            enemy.update(dt, self.player)
        
        # Remover inimigos mortos
        self.enemies = [e for e in self.enemies if e.alive]
        
        # Atualizar sistema de combate
        self.combat_system.update(dt)
        self.combat_system.check_collisions(self.player, self.enemies)
        
        # Atualizar câmera para seguir o jogador
        self._update_camera()
        
        # Atualizar partículas
        self.particle_system.update(dt)
        
        # Ciclo dia/noite
        self.elapsed_time += dt
        self.day_night_cycle = (self.elapsed_time % 60) / 60
        
        # Spawnar novos inimigos ocasionalmente
        if random.random() < 0.001:
            x = random.choice([100, self.map_width - 100])
            from src.backend.systems.entity_system import Enemy
            self.enemies.append(Enemy(x, 300, 'dragon', self.assets))
    
    def _update_camera(self):
        """Atualiza posição da câmera"""
        from config import SCREEN_WIDTH, SCREEN_HEIGHT
        
        # Seguir jogador
        self.camera_x = self.player.x - SCREEN_WIDTH // 4
        self.camera_y = self.player.y - SCREEN_HEIGHT // 2
        
        # Limitar câmera
        self.camera_x = max(0, min(self.camera_x, self.map_width - SCREEN_WIDTH))
        self.camera_y = max(0, min(self.camera_y, self.map_height - SCREEN_HEIGHT))
    
    def draw(self, surface: pygame.Surface):
        """Desenha o estado do jogo"""
        from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_BLACK
        
        # Fundo (com ciclo dia/noite)
        day_color = int(200 * (0.5 + 0.5 * math.cos(self.day_night_cycle * 2 * math.pi)))
        night_color = max(50, day_color // 2)
        bg_color = (night_color, night_color, day_color)
        surface.fill(bg_color)
        
        # Desenhar plataformas
        for platform in self.platforms:
            rect = pygame.Rect(
                platform.x - self.camera_x,
                platform.y - self.camera_y,
                platform.width,
                platform.height
            )
            if rect.colliderect(surface.get_rect()):
                pygame.draw.rect(surface, (100, 100, 100), rect)
                pygame.draw.rect(surface, (150, 150, 150), rect, 2)
        
        # Desenhar NPCs
        self.npc_manager.draw(surface, self.camera_x, self.camera_y)
        
        # Desenhar inimigos
        for enemy in self.enemies:
            enemy.draw(surface, self.camera_x, self.camera_y)
        
        # Desenhar jogador
        self.player.draw(surface, self.camera_x, self.camera_y)
        
        # Desenhar projéteis e efeitos de combate
        self.combat_system.draw(surface, self.camera_x, self.camera_y)
        
        # Partículas
        self.particle_system.draw(surface)
        
        # UI
        self.ui.draw(surface, self.player, self.enemies)
        
        # Menu de pausa
        if self.is_paused:
            self.pause_menu.draw(surface)
        
        # Debug info
        from config import DEBUG_MODE
        if DEBUG_MODE:
            debug_font = pygame.font.SysFont('arial', 12)
            debug_text = debug_font.render(
                f"Pos: ({int(self.player.x)}, {int(self.player.y)}) | Enemies: {len(self.enemies)}", 
                True, (255, 255, 255)
            )
            surface.blit(debug_text, (10, SCREEN_HEIGHT - 20))
