# 🏗️ Documentação de Desenvolvimento - Kingdom of Shadows

## Arquitetura do Jogo

```
┌─────────────────────────────────────────┐
│          Main Game Loop                 │
│  (src/game.py - Game class)             │
└──────────────┬──────────────────────────┘
               │
               ├─── State Manager ─────────────────┐
               │   (src/states/state_manager.py)    │
               │                                    │
               ├─── Asset Manager ────────────────┐ │
               │   (src/asset_manager.py)          │ │
               │                                   │ │
               └─── Active State ─────────────────┘ │
                    ├─ Menu State                    │
                    ├─ Character Creation State      │
                    ├─ Cutscene State                │
                    ├─ Gameplay State                │
                    └─ Settings State                │
                         │
                         ├─ Entity System
                         ├─ Particle System
                         ├─ UI System
                         ├─ NPC System
                         ├─ Combat System
                         └─ Quest System
```

## Padrões de Design Utilizados

### 1. **State Pattern**
Cada tela/estado do jogo é uma classe separada que implementa a interface padrão:
- `handle_input(events)`: Processa entrada
- `update(dt)`: Atualiza lógica
- `draw(surface)`: Renderiza na tela

**Exemplo**:
```python
class CustomState:
    def handle_input(self, events):
        pass
    
    def update(self, dt):
        pass
    
    def draw(self, surface):
        pass
```

### 2. **Observer Pattern**
O StateManager notifica sobre mudanças de estado via callbacks.

### 3. **Entity Component System (ECS) Básico**
- `Entity`: Classe base para objetos do mundo
- `Player`: Herda de Entity com lógica especial
- `Enemy`: Herda de Entity com IA
- Sistemas aplicam comportamentos: combate, partículas, etc.

## Como Adicionar Novos Recursos

### ✅ Adicionar um Novo Inimigo

1. **Criar classe em `src/systems/entity_system.py`**:
```python
class Werewolf(Enemy):
    def __init__(self, x, y, assets):
        super().__init__(x, y, 'werewolf', assets)
        self.max_health = 100
        self.speed = 3
        self.attack_damage = 20
        self.sprite = assets.get_sprite('werewolf')
```

2. **Adicionar sprite em `src/asset_manager.py`**:
```python
werewolf_surf = pygame.Surface((32, 64), pygame.SRCALPHA)
# ... desenhar o werewolf
self.sprites['werewolf'] = werewolf_surf
```

3. **Spawnar no jogo em `src/states/game_state.py`**:
```python
def _spawn_enemies(self):
    # ... inimigos existentes
    self.enemies.append(Werewolf(1800, 300, self.assets))
```

### ✅ Adicionar um Novo NPC

1. **Criar instância em `src/systems/npc_system.py`**:
```python
def _create_npcs(self):
    # ... NPCs existentes
    self.npcs.append(NPC(1200, 500, "Hunter", "hunter", self.assets))
```

2. **Adicionar diálogos na classe NPC**:
```python
elif self.npc_type == 'hunter':
    self.dialogues = [
        Dialogue(self.name, "Ei, caçador! Preciso de ajuda."),
        Dialogue(self.name, "Há criaturas estranhas nesta região."),
    ]
```

### ✅ Adicionar um Novo Feitiço

1. **Criar em `src/systems/combat_system.py`**:
```python
self.spells = {
    # ... feitiços existentes
    'ice_bolt': Spell('Ice Bolt', 25, 12, 1.2, 'ice'),
}
```

2. **Implementar em `_cast_ice_bolt()`** ou método similar

### ✅ Adicionar uma Nova Quest

1. **Criar em `src/systems/quest_system.py`**:
```python
def _create_quests(self):
    # ... quests existentes
    new_quest = Quest(
        "side_004",
        "O Guardião da Floresta",
        "Um guardião antigo protege a floresta sombria.",
        reward_xp=200,
        reward_gold=100
    )
    new_quest.add_objective("Encontrar o Guardião")
    new_quest.add_objective("Derrota o Guardião")
    self.quests["side_004"] = new_quest
```

### ✅ Adicionar um Novo Bioma/Região

1. **Expandir o mapa em `src/states/game_state.py`**:
```python
def _create_platforms(self):
    platforms = [
        # ... plataformas existentes
        pygame.Rect(3000, 250, 300, 30),  # Nova região
    ]
```

2. **Spawnar inimigos regionais na `_spawn_enemies()`**

### ✅ Adicionar Animações

1. **Sistema de frames em `src/systems/entity_system.py`**:
```python
class AnimatedEntity(Entity):
    def __init__(self, ...):
        super().__init__(...)
        self.animation_frames = []
        self.current_frame = 0
        self.frame_timer = 0
```

2. **Atualizar no método `update()`**:
```python
self.frame_timer += dt
if self.frame_timer > 0.1:
    self.current_frame = (self.current_frame + 1) % len(self.animation_frames)
    self.sprite = self.animation_frames[self.current_frame]
    self.frame_timer = 0
```

## Fluxo de Execução

```
1. main.py executa
2. src/game.py cria instância Game
3. Game inicializa:
   - Pygame
   - Asset Manager
   - State Manager
   - Todos os estados
4. Loop Principal:
   a. handle_events() -> processa entrada
   b. update(dt) -> atualiza lógica
   c. draw() -> renderiza
   d. pygame.display.flip() -> mostra na tela
```

## Estrutura de Arquivos Recomendada para Assets

```
assets/
├── sprites/
│   ├── player/
│   │   ├── knight_idle.png
│   │   ├── knight_walk.png
│   │   └── knight_attack.png
│   ├── enemies/
│   │   ├── dragon.png
│   │   ├── werewolf.png
│   │   └── witch.png
│   ├── npcs/
│   │   ├── merchant.png
│   │   ├── blacksmith.png
│   │   └── princess.png
│   ├── ui/
│   │   ├── button.png
│   │   ├── health_bar.png
│   │   └── menu_bg.png
│   └── environments/
│       ├── castle.png
│       ├── forest.png
│       └── mountain.png
├── audio/
│   ├── music/
│   │   ├── menu_theme.ogg
│   │   ├── forest_ambient.ogg
│   │   └── boss_battle.ogg
│   └── sfx/
│       ├── sword_slash.wav
│       ├── spell_cast.wav
│       ├── enemy_hit.wav
│       └── level_up.wav
└── fonts/
    └── medieval.ttf
```

## Variáveis de Configuração Importantes

Em `config.py`:

```python
# Resolução
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720

# Desempenho
FPS = 60

# Dificuldade
GAME_DIFFICULTY = "normal"  # easy, normal, hard, nightmare

# Debug
DEBUG_MODE = False
SHOW_HITBOXES = False
```

## Debugging

### Ativar Modo Debug
Em `config.py`:
```python
DEBUG_MODE = True
```

Isso mostra:
- Posição do jogador
- Número de inimigos
- Hitboxes

### Imprimir Logs
```python
print(f"[DEBUG] Jogador em: ({player.x}, {player.y})")
print(f"[INFO] Inimigos ativos: {len(self.enemies)}")
print(f"[ERRO] Falha ao carregar sprite")
```

## Testes

Para testar novos recursos:

1. **Teste de Carregamento**:
   ```python
   python -c "from src.game import Game; print('OK')"
   ```

2. **Teste de Importações**:
   ```python
   from src.systems.entity_system import Player, Enemy
   from src.systems.combat_system import CombatSystem
   ```

3. **Teste Unitário Básico**:
   ```python
   def test_combat_system():
       from src.systems.combat_system import Weapon
       sword = Weapon('Sword', 15, 1.5, 40)
       assert sword.damage == 15
       print("✓ Combat System OK")
   
   test_combat_system()
   ```

## Performance

### Otimizações Já Implementadas:
- ✅ Câmera culling (não renderiza fora da tela)
- ✅ Pool de partículas (limite máximo)
- ✅ Lazy loading de sprites
- ✅ Coleta de inimigos mortos

### Possíveis Otimizações Futuras:
- Quad tree para colisões
- Sprite batching
- LOD (Level of Detail)
- Tile-based rendering
- Preload de assets

## Recursos Úteis

### Pygame Docs
- https://www.pygame.org/docs/

### Pixel Art Tools
- Aseprite (pago)
- Piskel (grátis)
- GIMP (grátis)

### Game Design
- Game Programming Patterns
- Unity Manual
- GDC Talks

---

**Pronto para contribuir? Boa sorte! 🎮**
