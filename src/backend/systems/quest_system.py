"""
Sistema de Missões e Quests
"""

from enum import Enum
from typing import List, Dict, Optional, Callable


class QuestStatus(Enum):
    AVAILABLE = "available"
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"


class Quest:
    def __init__(self, quest_id: str, title: str, description: str, 
                 reward_xp: int = 100, reward_gold: int = 50):
        self.quest_id = quest_id
        self.title = title
        self.description = description
        self.status = QuestStatus.AVAILABLE
        self.reward_xp = reward_xp
        self.reward_gold = reward_gold
        self.progress = 0
        self.progress_target = 100
        self.objectives: List[str] = []
    
    def is_available(self) -> bool:
        return self.status == QuestStatus.AVAILABLE
    
    def is_active(self) -> bool:
        return self.status == QuestStatus.ACTIVE
    
    def is_complete(self) -> bool:
        return self.status == QuestStatus.COMPLETED
    
    def activate(self):
        self.status = QuestStatus.ACTIVE
    
    def complete(self):
        self.status = QuestStatus.COMPLETED
    
    def fail(self):
        self.status = QuestStatus.FAILED
    
    def add_objective(self, objective: str):
        self.objectives.append(objective)
    
    def update_progress(self, amount: int):
        self.progress = min(self.progress + amount, self.progress_target)


class QuestManager:
    def __init__(self):
        self.quests: Dict[str, Quest] = {}
        self.active_quests: List[str] = []
        self.completed_quests: List[str] = []
        self._create_quests()
    
    def _create_quests(self):
        """Cria quests do jogo"""
        # Quest Principal
        main_quest = Quest(
            "main_001",
            "Deferta do Senhor das Sombras",
            "O Senhor das Sombras conquistou o reino. Você deve encontrá-lo e derrotá-lo para restaurar a paz.",
            reward_xp=1000,
            reward_gold=500
        )
        main_quest.add_objective("Encontrar a entrada das Catacumbas Subterrâneas")
        main_quest.add_objective("Derrotar o Guardião das Catacumbas")
        main_quest.add_objective("Localizar o Senhor das Sombras")
        main_quest.add_objective("Derrotar o Senhor das Sombras")
        self.quests["main_001"] = main_quest
        
        # Side Quest 1: Dragão Carmesim
        dragon_quest = Quest(
            "side_001",
            "O Dragão Carmesim",
            "Um dragão antigo assola as montanhas geladas. Mate-o e prove sua bravura.",
            reward_xp=300,
            reward_gold=150
        )
        dragon_quest.add_objective("Encontrar o Dragão Carmesim")
        dragon_quest.add_objective("Derrotar o Dragão Carmesim")
        self.quests["side_001"] = dragon_quest
        
        # Side Quest 2: Bruxa da Lua Sangrenta
        witch_quest = Quest(
            "side_002",
            "A Bruxa da Lua Sangrenta",
            "Uma bruxa antiga envenena os pântanos. Elimine-a e purifique a terra.",
            reward_xp=250,
            reward_gold=120
        )
        witch_quest.add_objective("Encontrar o covil da Bruxa")
        witch_quest.add_objective("Derrotar a Bruxa da Lua Sangrenta")
        self.quests["side_002"] = witch_quest
        
        # Side Quest 3: Rei Espectral
        king_quest = Quest(
            "side_003",
            "O Rei Espectral",
            "Um rei antigo assombra o castelo abandonado. Trace paz para sua alma angustiada.",
            reward_xp=200,
            reward_gold=100
        )
        king_quest.add_objective("Explorar o castelo abandonado")
        king_quest.add_objective("Encontrar o Rei Espectral")
        king_quest.add_objective("Derrotar o Rei Espectral")
        self.quests["side_003"] = king_quest
    
    def get_quest(self, quest_id: str) -> Optional[Quest]:
        """Retorna uma quest pelo ID"""
        return self.quests.get(quest_id)
    
    def start_quest(self, quest_id: str) -> bool:
        """Inicia uma quest"""
        quest = self.get_quest(quest_id)
        if quest and quest.is_available():
            quest.activate()
            self.active_quests.append(quest_id)
            return True
        return False
    
    def complete_quest(self, quest_id: str) -> bool:
        """Completa uma quest"""
        quest = self.get_quest(quest_id)
        if quest and quest.is_active():
            quest.complete()
            self.active_quests.remove(quest_id)
            self.completed_quests.append(quest_id)
            return True
        return False
    
    def get_active_quests(self) -> List[Quest]:
        """Retorna todas as quests ativas"""
        return [self.get_quest(qid) for qid in self.active_quests if self.get_quest(qid)]
    
    def get_available_quests(self) -> List[Quest]:
        """Retorna todas as quests disponíveis"""
        return [q for q in self.quests.values() if q.is_available()]
    
    def get_completed_quests(self) -> List[Quest]:
        """Retorna todas as quests completas"""
        return [q for q in self.quests.values() if q.is_complete()]
    
    def get_quest_progress(self, quest_id: str) -> float:
        """Retorna o progresso de uma quest (0-1)"""
        quest = self.get_quest(quest_id)
        if quest and quest.progress_target > 0:
            return quest.progress / quest.progress_target
        return 0
