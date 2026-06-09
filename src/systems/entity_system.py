"""
Sistema de Entidades - Controla jogador, inimigos e NPCs
"""

import pygame
import math


class Entity:
    def __init__(self, x: float, y: float, width: int, height: int):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.vx = 0
        self.vy = 0
        self.health = 100
        self.max_health = 100
        self.alive = True
        self.sprite = None
        self.animation_frame = 0
        self.facing_right = True
    
    def update(self, dt: float):
        """Atualiza a entidade"""
        self.x += self.vx * dt
        self.y += self.vy * dt
    
    def draw(self, surface: pygame.Surface, camera_x: float = 0, camera_y: float = 0):
        """Desenha a entidade"""
        draw_x = int(self.x - camera_x)
        draw_y = int(self.y - camera_y)
        
        if self.sprite:
            if not self.facing_right:
                self.sprite = pygame.transform.flip(self.sprite, True, False)
            surface.blit(self.sprite, (draw_x, draw_y))
    
    def get_rect(self) -> pygame.Rect:
        """Retorna o retângulo da entidade"""
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def take_damage(self, damage: int):
        """Recebe dano"""
        self.health = max(0, self.health - damage)
        if self.health <= 0:
            self.alive = False
    
    def heal(self, amount: int):
        """Recupera vida"""
        self.health = min(self.max_health, self.health + amount)


class Player(Entity):
    def __init__(self, x: float, y: float, assets):
        super().__init__(x, y, 32, 64)
        self.assets = assets
        self.sprite = assets.get_sprite('knight')
        self.max_health = 100
        self.health = self.max_health
        self.stamina = 100
        self.max_stamina = 100
        self.mana = 50
        self.max_mana = 50
        
        # Combat
        self.equipped_weapon = 'sword'
        self.equipped_shield = True
        self.attack_cooldown = 0
        self.is_attacking = False
        self.attack_range = 40
        self.attack_damage = 15
        
        # Movement
        self.jump_power = 15
        self.is_grounded = False
        self.gravity = 0.5
        
        # Stats
        self.level = 1
        self.experience = 0
        self.gold = 100
        
        # Inventory
        self.inventory = []
        self.equipment = {}
    
    def handle_input(self, keys, events):
        """Processa entrada do jogador"""
        self.vx = 0
        
        if keys[pygame.K_a]:
            self.vx = -5
            self.facing_right = False
        elif keys[pygame.K_d]:
            self.vx = 5
            self.facing_right = True
        
        if keys[pygame.K_w]:
            if self.is_grounded:
                self.vy = -self.jump_power
                self.is_grounded = False
        
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    self.attack()
                elif event.key == pygame.K_e:
                    self.use_special_ability()
    
    def attack(self):
        """Ataca com a arma equipada"""
        if self.attack_cooldown <= 0 and self.stamina > 10:
            self.is_attacking = True
            self.attack_cooldown = 0.5
            self.stamina -= 10
    
    def use_special_ability(self):
        """Usa habilidade especial"""
        if self.mana > 20:
            # Dodge/esquiva
            self.vx = 15 if self.facing_right else -15
            self.mana -= 20
    
    def update(self, dt: float, obstacles: list = None):
        """Atualiza o jogador"""
        # Aplicar gravidade
        self.vy += self.gravity
        self.vy = min(self.vy, 10)  # Terminal velocity
        
        # Regenração
        self.stamina = min(self.max_stamina, self.stamina + 20 * dt)
        self.mana = min(self.max_mana, self.mana + 5 * dt)
        
        # Atualizar cooldown
        self.attack_cooldown = max(0, self.attack_cooldown - dt)
        
        # Movimento
        self.x += self.vx * dt
        self.y += self.vy * dt
        
        # Verificar colisão com chão
        self.is_grounded = self.y + self.height >= 600  # Altura do chão
        if self.is_grounded:
            self.y = 600 - self.height
            self.vy = 0
        
        # Limites do mapa
        self.x = max(0, min(self.x, 3200 - self.width))


class Enemy(Entity):
    def __init__(self, x: float, y: float, enemy_type: str, assets):
        super().__init__(x, y, 32, 64)
        self.assets = assets
        self.enemy_type = enemy_type
        self.sprite = assets.get_sprite('dragon')
        self.max_health = 50
        self.health = self.max_health
        self.speed = 2
        self.patrol_distance = 200
        self.start_x = x
        self.attack_cooldown = 0
        self.detection_range = 300
    
    def update(self, dt: float, player: Player = None):
        """Atualiza o inimigo"""
        # IA patrulha
        if player and math.hypot(player.x - self.x, player.y - self.y) < self.detection_range:
            # Perseguir jogador
            direction = 1 if player.x > self.x else -1
            self.vx = self.speed * direction
            self.facing_right = direction > 0
            
            # Atacar se perto
            if abs(player.x - self.x) < 60 and self.attack_cooldown <= 0:
                player.take_damage(10)
                self.attack_cooldown = 1.0
        else:
            # Patrulha
            distance_from_start = self.x - self.start_x
            if abs(distance_from_start) > self.patrol_distance:
                self.vx = -self.speed if distance_from_start > 0 else self.speed
            else:
                self.vx = 2 if self.facing_right else -2
        
        # Atualizar
        self.x += self.vx * dt
        self.attack_cooldown = max(0, self.attack_cooldown - dt)
        
        # Aplicar gravidade
        self.vy += 0.5
        self.y += self.vy * dt
        
        # Colisão com chão
        if self.y + self.height >= 600:
            self.y = 600 - self.height
            self.vy = 0
