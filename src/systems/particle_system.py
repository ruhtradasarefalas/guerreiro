"""
Sistema de Partículas - Cria efeitos visuais como fogo e cinzas
"""

import pygame
import math
import random
from typing import List


class Particle:
    def __init__(self, x: float, y: float, vx: float, vy: float, 
                 lifetime: float, color: tuple, size: int):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.color = color
        self.size = size
        self.gravity = 0.1
    
    def update(self, dt: float):
        """Atualiza a partícula"""
        self.x += self.vx * dt
        self.y += self.vy * dt
        self.vy += self.gravity * dt
        self.lifetime -= dt
    
    def draw(self, surface: pygame.Surface):
        """Desenha a partícula"""
        alpha = int(255 * (self.lifetime / self.max_lifetime))
        fade_color = (*self.color[:3], alpha) if len(self.color) > 3 else self.color
        
        # Criar superfície transparente
        particle_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        pygame.draw.circle(particle_surf, (*self.color, alpha), 
                          (self.size, self.size), self.size)
        
        surface.blit(particle_surf, (int(self.x - self.size), int(self.y - self.size)))
    
    def is_alive(self) -> bool:
        """Verifica se a partícula ainda está viva"""
        return self.lifetime > 0


class ParticleSystem:
    def __init__(self, max_particles: int = 1000):
        self.particles: List[Particle] = []
        self.max_particles = max_particles
    
    def emit(self, x: float, y: float, count: int, particle_type: str = 'fire'):
        """Emite partículas"""
        from config import COLOR_RED, COLOR_GOLD, COLOR_DARK_RED
        
        for _ in range(count):
            if len(self.particles) >= self.max_particles:
                break
            
            if particle_type == 'fire':
                color = random.choice([COLOR_RED, COLOR_GOLD, COLOR_DARK_RED])
                vx = random.uniform(-0.5, 0.5)
                vy = random.uniform(-2, -0.5)
                lifetime = random.uniform(0.5, 1.5)
                size = random.randint(2, 6)
            
            elif particle_type == 'ash':
                color = (100, 100, 100)
                vx = random.uniform(-0.2, 0.2)
                vy = random.uniform(-0.5, 0.2)
                lifetime = random.uniform(1, 3)
                size = random.randint(1, 3)
            
            elif particle_type == 'magic':
                color = random.choice([(100, 150, 255), (200, 100, 255)])
                angle = random.uniform(0, 2 * math.pi)
                speed = random.uniform(1, 3)
                vx = math.cos(angle) * speed
                vy = math.sin(angle) * speed
                lifetime = random.uniform(0.8, 2)
                size = random.randint(3, 8)
            
            else:
                continue
            
            particle = Particle(x, y, vx, vy, lifetime, color, size)
            self.particles.append(particle)
    
    def update(self, dt: float):
        """Atualiza todas as partículas"""
        self.particles = [p for p in self.particles if p.is_alive()]
        for particle in self.particles:
            particle.update(dt)
    
    def draw(self, surface: pygame.Surface):
        """Desenha todas as partículas"""
        for particle in self.particles:
            particle.draw(surface)
    
    def clear(self):
        """Limpa todas as partículas"""
        self.particles.clear()
