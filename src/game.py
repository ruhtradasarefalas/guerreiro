"""
Motor Principal do Jogo
"""

import pygame
import sys
import os
# Ensure the project root (containing config.py) is on the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__FILE__), '..')))
from config import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, WINDOW_TITLE, MASTER_VOLUME, MUSIC_VOLUME


class Game:
    def __init__(self):
        # Inicializar Pygame
        pygame.init()
        pygame.mixer.init()
        
        # Setup de display
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        self.fps = FPS
        self.clock = pygame.time.Clock()
        from src.frontend.systems.renderer import Renderer
        self.renderer = Renderer(self.screen, target_fps=self.fps)
        self.running = True
        from src.frontend.asset_manager import AssetManager
        self.assets = AssetManager()
        
        # State manager
        from src.frontend.states.state_manager import StateManager, GameState
        self.state_manager = StateManager()
        
        # Estados
        from src.frontend.states.menu_state import MenuState
        from src.frontend.states.character_creation_state import CharacterCreationState
        from src.frontend.states.cutscene_state import CutsceneState
        from src.frontend.states.game_state import GameplayState
        from src.frontend.states.settings_state import SettingsState
        
        # Criar instâncias dos estados
        self.menu_state = MenuState(self.assets, self.state_manager, self._change_state)
        self.character_creation_state = CharacterCreationState(self.assets, self.state_manager, self._change_state)
        self.cutscene_state = CutsceneState(self.assets, self.state_manager, self._change_state)
        self.gameplay_state = GameplayState(self.assets, self.state_manager, self._change_state)
        self.settings_state = SettingsState(self.assets, self.state_manager, self._change_state)
        
        # Iniciar com menu
        self.state_manager.push_state(GameState.MENU)
    
    def _change_state(self, new_state):
        """Muda o estado atual"""
        self.state_manager.push_state(new_state)
    
    def _get_current_state_object(self):
        """Retorna o objeto do estado atual"""
        from src.frontend.states.state_manager import GameState
        
        current = self.state_manager.get_current_state()
        
        if current == GameState.MENU:
            return self.menu_state
        elif current == GameState.CHARACTER_CREATION:
            return self.character_creation_state
        elif current == GameState.CUTSCENE:
            return self.cutscene_state
        elif current == GameState.GAMEPLAY:
            return self.gameplay_state
        elif current == GameState.SETTINGS:
            return self.settings_state
        
        return None
    
    def handle_events(self):
        """Processa eventos"""
        events = pygame.event.get()
        
        for event in events:
            if event.type == pygame.QUIT:
                self.running = False
        
        state_obj = self._get_current_state_object()
        if state_obj:
            result = state_obj.handle_input(events)
            if result == 'exit':
                self.running = False
    
    def update(self, dt: float):
        """Atualiza o jogo"""
        state_obj = self._get_current_state_object()
        if state_obj:
            state_obj.update(dt)
    
    def draw(self):
        """Desenha o jogo"""
        state_obj = self._get_current_state_object()
        if state_obj:
            state_obj.draw(self.screen)
        
        pygame.display.flip()
    
    def run(self):
        """Loop principal do jogo"""
        while self.running:
            dt = self.clock.tick(self.fps) / 1000.0
            
            self.handle_events()
            self.update(dt)
            self.draw()
        
        pygame.quit()
        sys.exit()


def main():
    """Função principal"""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
