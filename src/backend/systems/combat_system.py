"""
Sistema de Combate Avançado
"""

import pygame
import math
from typing import List, Optional


class Weapon:
    def __init__(self, name: str, damage: int, attack_speed: float, range: int):
        self.name = name
        self.damage = damage
        self.attack_speed = attack_speed
        self.range = range
        self.cooldown = 0
    
    def is_ready(self) -> bool:
        return self.cooldown <= 0
    
    def use(self):
        self.cooldown = 1.0 / self.attack_speed


class Spell:
    def __init__(self, name: str, damage: int, mana_cost: int, cooldown: float, spell_type: str):
        self.name = name
        self.damage = damage
        self.mana_cost = mana_cost
        self.cooldown = cooldown
        self.spell_type = spell_type  # 'fireball', 'lightning', 'heal', 'shield'
        self.current_cooldown = 0
    
    def is_ready(self, current_mana: int) -> bool:
        return self.current_cooldown <= 0 and current_mana >= self.mana_cost


class Projectile:
    def __init__(self, x: float, y: float, vx: float, vy: float, 
                 damage: int, lifetime: float, source: str = 'player'):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.damage = damage
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.source = source  # 'player' ou 'enemy'
        self.alive = True
    
    def update(self, dt: float):
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.lifetime -= dt
        if self.lifetime <= 0:
            self.alive = False
    
    def draw(self, surface: pygame.Surface, camera_x: float = 0, camera_y: float = 0):
        from config import COLOR_RED, COLOR_GOLD
        
        draw_x = int(self.x - camera_x)
        draw_y = int(self.y - camera_y)
        
        color = COLOR_RED if self.source == 'player' else COLOR_GOLD
        pygame.draw.circle(surface, color, (draw_x, draw_y), 3)
    
    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x - 3, self.y - 3, 6, 6)


class CombatSystem:
    def __init__(self, assets):
        self.assets = assets
        self.projectiles: List[Projectile] = []
        
        # Definir armas disponíveis
        self.weapons = {
            'sword': Weapon('Sword', 15, 1.5, 40),
            'greatsword': Weapon('Greatsword', 25, 0.8, 50),
            'bow': Weapon('Bow', 12, 2.0, 200),
        }
        
        # Definir feitiços disponíveis
        self.spells = {
            'fireball': Spell('Fireball', 30, 15, 1.5, 'fireball'),
            'lightning': Spell('Lightning Strike', 40, 25, 2.0, 'lightning'),
            'heal': Spell('Heal', 0, 20, 2.0, 'heal'),
            'shield': Spell('Magical Shield', 0, 10, 3.0, 'shield'),
        }
    
    def cast_spell(self, spell_name: str, player, events):
        """Lança um feitiço"""
        if spell_name not in self.spells:
            return False
        
        spell = self.spells[spell_name]
        
        if not spell.is_ready(player.mana):
            return False
        
        player.mana -= spell.mana_cost
        spell.current_cooldown = spell.cooldown
        
        if spell.spell_type == 'fireball':
            self._cast_fireball(player)
        elif spell.spell_type == 'lightning':
            self._cast_lightning(player)
        elif spell.spell_type == 'heal':
            player.heal(40)
        elif spell.spell_type == 'shield':
            player.shield_active = True
            player.shield_cooldown = 5.0
        
        return True
    
    def _cast_fireball(self, player):
        """Lança bola de fogo"""
        direction = 1 if player.facing_right else -1
        projectile = Projectile(
            player.x + 20, player.y + 30,
            10 * direction, -5,
            30, 5.0, 'player'
        )
        self.projectiles.append(projectile)
    
    def _cast_lightning(self, player):
        """Lança relâmpago"""
        # Encontrar inimigo mais próximo
        # Por enquanto, apenas efeito visual
        pass
    
    def ranged_attack(self, player, enemies):
        """Ataque à distância com arco"""
        if player.equipped_weapon == 'bow':
            direction = 1 if player.facing_right else -1
            projectile = Projectile(
                player.x + 20, player.y + 30,
                12 * direction, 0,
                15, 10.0, 'player'
            )
            self.projectiles.append(projectile)
    
    def update(self, dt: float):
        """Atualiza sistema de combate"""
        # Atualizar cooldowns de feitiços
        for spell in self.spells.values():
            spell.current_cooldown = max(0, spell.current_cooldown - dt)
        
        # Atualizar cooldowns de armas
        for weapon in self.weapons.values():
            weapon.cooldown = max(0, weapon.cooldown - dt)
        
        # Atualizar projéteis
        self.projectiles = [p for p in self.projectiles if p.alive]
        for projectile in self.projectiles:
            projectile.update(dt)
    
    def check_collisions(self, player, enemies: List):
        """Verifica colisões de projéteis"""
        for projectile in self.projectiles:
            if projectile.source == 'player':
                # Verificar colisão com inimigos
                for enemy in enemies:
                    if projectile.get_rect().colliderect(enemy.get_rect()):
                        enemy.take_damage(projectile.damage)
                        projectile.alive = False
            else:
                # Verificar colisão com jogador
                if projectile.get_rect().colliderect(player.get_rect()):
                    if not hasattr(player, 'shield_active') or not player.shield_active:
                        player.take_damage(projectile.damage)
                    projectile.alive = False
    
    def draw(self, surface: pygame.Surface, camera_x: float = 0, camera_y: float = 0):
        """Desenha projéteis"""
        for projectile in self.projectiles:
            projectile.draw(surface, camera_x, camera_y)
