"""
Sistema de NPCs e Diálogos
"""

import pygame
from typing import List, Dict, Optional


class Dialogue:
    def __init__(self, speaker: str, text: str, choices: List[str] = None):
        self.speaker = speaker
        self.text = text
        self.choices = choices or []


class NPC:
    def __init__(self, x: float, y: float, name: str, npc_type: str, assets):
        self.x = x
        self.y = y
        self.name = name
        self.npc_type = npc_type  # 'merchant', 'blacksmith', 'wizard', etc
        self.assets = assets
        self.width = 32
        self.height = 64
        self.dialogues: List[Dialogue] = []
        self.current_dialogue_idx = 0
        self.quest = None
        self.inventory = []
        self.sprite = assets.get_sprite('knight')  # Placeholder
        self.interaction_range = 100
        self.talking_to_player = False
        self.setup_dialogues()
    
    def setup_dialogues(self):
        """Configura diálogos do NPC"""
        if self.npc_type == 'merchant':
            self.dialogues = [
                Dialogue(self.name, "Bem-vindo ao meu comércio, viajante!"),
                Dialogue(self.name, "Tenho as melhores espadas do reino."),
                Dialogue(self.name, "Interessado em algo?"),
            ]
        elif self.npc_type == 'blacksmith':
            self.dialogues = [
                Dialogue(self.name, "Olá! Sou o ferreiro deste reino."),
                Dialogue(self.name, "Posso forjar armas e armaduras para você."),
                Dialogue(self.name, "Traga ouro e materiais!"),
            ]
        elif self.npc_type == 'wizard':
            self.dialogues = [
                Dialogue(self.name, "Ah, um guerreiro! Bem-vindo."),
                Dialogue(self.name, "Posso ensinã-lo magia elemental."),
                Dialogue(self.name, "A escuridão cresce... você pode ajudar?"),
            ]
        elif self.npc_type == 'princess':
            self.dialogues = [
                Dialogue(self.name, "Por favor, você pode me ajudar?"),
                Dialogue(self.name, "Meu reino está sob maldição."),
                Dialogue(self.name, "O Senhor das Sombras deve ser derrotado!"),
            ]
        else:
            self.dialogues = [
                Dialogue(self.name, "Olá, viajante!"),
            ]
    
    def draw(self, surface: pygame.Surface, camera_x: float = 0, camera_y: float = 0):
        """Desenha o NPC"""
        draw_x = int(self.x - camera_x)
        draw_y = int(self.y - camera_y)
        
        # Desenhar sprite
        if self.sprite:
            surface.blit(self.sprite, (draw_x, draw_y))
        
        # Nome acima do NPC
        font = pygame.font.SysFont('arial', 12)
        name_text = font.render(self.name, True, (255, 255, 0))
        surface.blit(name_text, (draw_x - 10, draw_y - 20))
    
    def get_rect(self) -> pygame.Rect:
        """Retorna o retângulo do NPC"""
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def interact(self, player):
        """Inicia interação com jogador"""
        import math
        distance = math.hypot(player.x - self.x, player.y - self.y)
        if distance <= self.interaction_range:
            self.talking_to_player = True
            return True
        return False
    
    def get_current_dialogue(self) -> Optional[Dialogue]:
        """Retorna o diálogo atual"""
        if self.current_dialogue_idx < len(self.dialogues):
            return self.dialogues[self.current_dialogue_idx]
        return None
    
    def next_dialogue(self):
        """Avança para o próximo diálogo"""
        self.current_dialogue_idx = min(self.current_dialogue_idx + 1, len(self.dialogues) - 1)
    
    def reset_dialogue(self):
        """Reseta o diálogo"""
        self.current_dialogue_idx = 0
        self.talking_to_player = False


class DialogueBox:
    def __init__(self, assets):
        self.assets = assets
        self.visible = False
        self.current_npc: Optional[NPC] = None
        self.animation_progress = 0
        self.animation_speed = 2
    
    def show_dialogue(self, npc: NPC):
        """Mostra diálogo de um NPC"""
        self.visible = True
        self.current_npc = npc
        self.animation_progress = 0
    
    def hide_dialogue(self):
        """Esconde o diálogo"""
        self.visible = False
        self.current_npc = None
        if self.current_npc:
            self.current_npc.talking_to_player = False
    
    def draw(self, surface: pygame.Surface):
        """Desenha a caixa de diálogo"""
        from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_DARK_RED, COLOR_WHITE, COLOR_GOLD
        
        if not self.visible or not self.current_npc:
            return
        
        # Animar entrada
        self.animation_progress = min(self.animation_progress + self.animation_speed, 100)
        alpha = int(255 * (self.animation_progress / 100))
        
        # Dimensões da caixa de diálogo
        box_width = 800
        box_height = 200
        box_x = (SCREEN_WIDTH - box_width) // 2
        box_y = SCREEN_HEIGHT - box_height - 50
        
        # Desenhar fundo
        dialogue_box = pygame.Surface((box_width, box_height))
        dialogue_box.fill(COLOR_DARK_RED)
        pygame.draw.rect(dialogue_box, COLOR_GOLD, dialogue_box.get_rect(), 3)
        dialogue_box.set_alpha(alpha)
        surface.blit(dialogue_box, (box_x, box_y))
        
        # Desenhar texto
        dialogue = self.current_npc.get_current_dialogue()
        if dialogue:
            # Nome do NPC
            name_font = self.assets.get_font('medium')
            name_text = name_font.render(dialogue.speaker + ":", True, COLOR_GOLD)
            surface.blit(name_text, (box_x + 20, box_y + 15))
            
            # Texto do diálogo
            dialogue_font = self.assets.get_font('small')
            lines = self._wrap_text(dialogue.text, 70)
            for i, line in enumerate(lines):
                line_text = dialogue_font.render(line, True, COLOR_WHITE)
                surface.blit(line_text, (box_x + 20, box_y + 50 + i * 30))
        
        # Instruções
        instructions_font = self.assets.get_font('tiny')
        instructions_text = instructions_font.render("ENTER: Next | ESC: Close", True, COLOR_GOLD)
        surface.blit(instructions_text, (box_x + 20, box_y + box_height - 30))
    
    @staticmethod
    def _wrap_text(text: str, chars_per_line: int) -> List[str]:
        """Quebra texto em múltiplas linhas"""
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line) + len(word) + 1 <= chars_per_line:
                current_line += word + " "
            else:
                if current_line:
                    lines.append(current_line.strip())
                current_line = word + " "
        
        if current_line:
            lines.append(current_line.strip())
        
        return lines


class NPCManager:
    def __init__(self, assets):
        self.assets = assets
        self.npcs: List[NPC] = []
        self.dialogue_box = DialogueBox(assets)
        self._create_npcs()
    
    def _create_npcs(self):
        """Cria NPCs no mapa"""
        # Comerciante
        self.npcs.append(NPC(500, 500, "Merchant", "merchant", self.assets))
        
        # Ferreiro
        self.npcs.append(NPC(800, 500, "Blacksmith", "blacksmith", self.assets))
        
        # Mago
        self.npcs.append(NPC(1500, 500, "Arch-Mage", "wizard", self.assets))
        
        # Princesa
        self.npcs.append(NPC(2500, 500, "Princess", "princess", self.assets))
    
    def update(self, player, events):
        """Atualiza NPCs e diálogos"""
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    # Verificar interação com NPCs próximos
                    for npc in self.npcs:
                        if npc.interact(player):
                            self.dialogue_box.show_dialogue(npc)
                
                elif event.key == pygame.K_RETURN:
                    if self.dialogue_box.visible and self.dialogue_box.current_npc:
                        self.dialogue_box.current_npc.next_dialogue()
                
                elif event.key == pygame.K_ESCAPE:
                    if self.dialogue_box.visible:
                        self.dialogue_box.hide_dialogue()
    
    def draw(self, surface: pygame.Surface, camera_x: float, camera_y: float):
        """Desenha NPCs e diálogos"""
        for npc in self.npcs:
            npc.draw(surface, camera_x, camera_y)
        
        self.dialogue_box.draw(surface)
