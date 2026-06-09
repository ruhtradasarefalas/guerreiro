"""
Carregador de Assets Externos - Para sprites e sons personalizados
"""

import os
import pygame
from typing import Optional, Dict


class ExternalAssetLoader:
    """
    Carrega assets (sprites, sons) de arquivos externos.
    Use esta classe para adicionar seus próprios sprites e sons.
    """
    
    @staticmethod
    def load_sprite_directory(directory: str) -> Dict[str, pygame.Surface]:
        """
        Carrega todos os arquivos de imagem de um diretório.
        
        Args:
            directory: Caminho do diretório com as imagens
        
        Returns:
            Dicionário com nome do arquivo como chave e Surface como valor
        """
        sprites = {}
        
        if not os.path.exists(directory):
            print(f"[AVISO] Diretório {directory} não encontrado!")
            return sprites
        
        for filename in os.listdir(directory):
            if filename.endswith(('.png', '.jpg', '.bmp')):
                filepath = os.path.join(directory, filename)
                try:
                    name = os.path.splitext(filename)[0]
                    surface = pygame.image.load(filepath)
                    sprites[name] = surface
                    print(f"[OK] Carregado sprite: {name}")
                except Exception as e:
                    print(f"[ERRO] Falha ao carregar {filename}: {e}")
        
        return sprites
    
    @staticmethod
    def load_sound_directory(directory: str) -> Dict[str, pygame.mixer.Sound]:
        """
        Carrega todos os arquivos de som de um diretório.
        
        Args:
            directory: Caminho do diretório com os sons
        
        Returns:
            Dicionário com nome do arquivo como chave e Sound como valor
        """
        sounds = {}
        
        if not os.path.exists(directory):
            print(f"[AVISO] Diretório {directory} não encontrado!")
            return sounds
        
        for filename in os.listdir(directory):
            if filename.endswith(('.wav', '.ogg', '.mp3')):
                filepath = os.path.join(directory, filename)
                try:
                    name = os.path.splitext(filename)[0]
                    sound = pygame.mixer.Sound(filepath)
                    sounds[name] = sound
                    print(f"[OK] Carregado som: {name}")
                except Exception as e:
                    print(f"[ERRO] Falha ao carregar {filename}: {e}")
        
        return sounds
    
    @staticmethod
    def load_music(filepath: str) -> bool:
        """
        Carrega e toca música de fundo.
        
        Args:
            filepath: Caminho do arquivo de música
        
        Returns:
            True se carregado com sucesso, False caso contrário
        """
        try:
            if os.path.exists(filepath):
                pygame.mixer.music.load(filepath)
                pygame.mixer.music.play(-1)  # Loop infinito
                print(f"[OK] Música carregada: {filepath}")
                return True
            else:
                print(f"[AVISO] Arquivo de música não encontrado: {filepath}")
                return False
        except Exception as e:
            print(f"[ERRO] Falha ao carregar música: {e}")
            return False


class AssetBuilder:
    """
    Helper para construir estrutura de assets.
    """
    
    @staticmethod
    def create_asset_structure():
        """Cria a estrutura de diretórios de assets se não existir."""
        directories = [
            'assets',
            'assets/sprites',
            'assets/sprites/player',
            'assets/sprites/enemies',
            'assets/sprites/npcs',
            'assets/sprites/ui',
            'assets/sprites/environments',
            'assets/audio',
            'assets/audio/music',
            'assets/audio/sfx',
        ]
        
        for directory in directories:
            if not os.path.exists(directory):
                os.makedirs(directory)
                print(f"[OK] Diretório criado: {directory}")


# Instruções para Adicionar Assets Personalizados:
"""
1. SPRITES:
   - Coloque arquivos PNG em: assets/sprites/
   - Organize por tipo: player/, enemies/, npcs/, etc.
   - Use nomes descritivos: knight.png, dragon.png, etc.
   
   Exemplo de uso:
   ```python
   from src.asset_loader import ExternalAssetLoader
   custom_sprites = ExternalAssetLoader.load_sprite_directory('assets/sprites/player')
   asset_manager.sprites.update(custom_sprites)
   ```

2. SONS:
   - Coloque arquivos WAV/OGG em: assets/audio/sfx/
   - Para música de fundo: assets/audio/music/
   - Use formatos: .wav, .ogg (melhor compatibilidade)
   
   Exemplo de uso:
   ```python
   from src.asset_loader import ExternalAssetLoader
   sfx = ExternalAssetLoader.load_sound_directory('assets/audio/sfx')
   asset_manager.sounds.update(sfx)
   ```

3. MÚSICA:
   - Coloque música em: assets/audio/music/
   
   Exemplo de uso:
   ```python
   from src.asset_loader import ExternalAssetLoader
   ExternalAssetLoader.load_music('assets/audio/music/main_theme.ogg')
   ```

4. DIMENSÕES RECOMENDADAS:
   - Sprites de personagem: 32x64 pixels ou múltiplos
   - Sprites de inimigos: 32x64 a 64x64 pixels
   - Sprites de itens: 16x16 a 32x32 pixels
   - UI: Escalar conforme necessário

5. FORMATO DE CORES:
   - Use PNG com transparência (RGBA)
   - Paleta de cores: Preto, Vermelho, Cinza, Prata
   - Estilo Pixel Art para consistência
"""
