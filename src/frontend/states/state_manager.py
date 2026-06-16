"""
Gerenciador de Estados - Controla transições entre diferentes telas
"""

from enum import Enum
from typing import Optional, Dict, Any


class GameState(Enum):
    MENU = "menu"
    CHARACTER_CREATION = "character_creation"
    CUTSCENE = "cutscene"
    GAMEPLAY = "gameplay"
    SETTINGS = "settings"
    PAUSE = "pause"
    GAME_OVER = "game_over"


class StateManager:
    def __init__(self):
        self.current_state: Optional[GameState] = None
        self.previous_state: Optional[GameState] = None
        self.state_objects: Dict[GameState, Any] = {}
        self.data: Dict[str, Any] = {
            'player_character': None,
            'game_progress': 0,
            'settings': {
                'difficulty': 'normal',
                'volume': 70,
                'show_subtitles': True,
            }
        }
    
    def push_state(self, new_state: GameState):
        """Muda para um novo estado"""
        self.previous_state = self.current_state
        self.current_state = new_state
    
    def pop_state(self):
        """Volta ao estado anterior"""
        if self.previous_state:
            self.current_state = self.previous_state
            self.previous_state = None
    
    def get_current_state(self) -> Optional[GameState]:
        """Retorna o estado atual"""
        return self.current_state
    
    def register_state_object(self, state: GameState, obj: Any):
        """Registra um objeto de estado"""
        self.state_objects[state] = obj
    
    def get_state_object(self, state: GameState) -> Optional[Any]:
        """Retorna um objeto de estado"""
        return self.state_objects.get(state)
    
    def set_data(self, key: str, value: Any):
        """Define dados globais"""
        self.data[key] = value
    
    def get_data(self, key: str, default: Any = None) -> Any:
        """Obtém dados globais"""
        return self.data.get(key, default)
