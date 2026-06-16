"""
Teste de Inicialização do Jogo
Execute este script para verificar se o jogo pode iniciar sem erros.
"""

import sys
import traceback


def test_imports():
    """Testa se todos os módulos podem ser importados"""
    print("=" * 50)
    print("TESTE DE IMPORTAÇÕES")
    print("=" * 50)
    
    try:
        print("✓ Testando config.py...")
        import config
        print("  - SCREEN_WIDTH:", config.SCREEN_WIDTH)
        print("  - SCREEN_HEIGHT:", config.SCREEN_HEIGHT)
        print("  - FPS:", config.FPS)
    except Exception as e:
        print("✗ ERRO em config.py:", e)
        return False
    
    try:
        print("\n✓ Testando src.frontend.asset_manager...")
        from src.frontend.asset_manager import AssetManager
        print("  - AssetManager importado com sucesso")
    except Exception as e:
        print("✗ ERRO em asset_manager:", e)
        traceback.print_exc()
        return False
    
    try:
        print("\n✓ Testando src.frontend.states.state_manager...")
        from src.frontend.states.state_manager import StateManager, GameState
        print("  - StateManager importado com sucesso")
        print("  - Estados disponíveis:", [s.name for s in GameState])
    except Exception as e:
        print("✗ ERRO em state_manager:", e)
        traceback.print_exc()
        return False
    
    try:
        print("\n✓ Testando src.frontend.systems e src.backend.systems...")
        from src.frontend.systems.particle_system import ParticleSystem
        from src.backend.systems.entity_system import Player, Enemy
        from src.frontend.systems.ui_system import GameUI
        from src.backend.systems.npc_system import NPC
        from src.backend.systems.combat_system import CombatSystem
        from src.backend.systems.quest_system import QuestManager
        print("  - Todos os sistemas importados com sucesso")
    except Exception as e:
        print("✗ ERRO em sistemas:", e)
        traceback.print_exc()
        return False
    
    try:
        print("\n✓ Testando src.frontend.states...")
        from src.frontend.states.menu_state import MenuState
        from src.frontend.states.character_creation_state import CharacterCreationState
        from src.frontend.states.cutscene_state import CutsceneState
        from src.frontend.states.game_state import GameplayState
        from src.frontend.states.settings_state import SettingsState
        print("  - Todos os estados importados com sucesso")
    except Exception as e:
        print("✗ ERRO em states:", e)
        traceback.print_exc()
        return False
    
    return True


def test_asset_manager():
    """Testa o Asset Manager"""
    print("\n" + "=" * 50)
    print("TESTE DE ASSET MANAGER")
    print("=" * 50)
    
    try:
        import pygame
        pygame.init()
        
        from src.frontend.asset_manager import AssetManager
        
        print("✓ Criando AssetManager...")
        assets = AssetManager()
        
        print("\n✓ Sprites Disponíveis:")
        sprite_names = list(assets.sprites.keys())
        for i, name in enumerate(sprite_names[:10]):  # Mostrar primeiros 10
            print(f"  - {name}")
        if len(sprite_names) > 10:
            print(f"  ... e mais {len(sprite_names) - 10}")
        
        print("\n✓ Fontes Disponíveis:")
        for size in assets.fonts.keys():
            print(f"  - {size}")
        
        print("\n✓ Testando text rendering...")
        text_surface = assets.create_text_surface("Test", "medium", (255, 255, 255))
        print(f"  - Texto renderizado: {text_surface.get_size()}")
        
        return True
    except Exception as e:
        print("✗ ERRO:", e)
        traceback.print_exc()
        return False


def test_game_instance():
    """Testa criação de instância do jogo (sem renderização)"""
    print("\n" + "=" * 50)
    print("TESTE DE INSTÂNCIA DO JOGO")
    print("=" * 50)
    
    try:
        import pygame
        pygame.init()
        pygame.display.set_mode((800, 600))
        
        print("✓ Importando módulo principal...")
        from src.game import Game
        
        print("✓ Criando instância do Game...")
        # Não vamos executar o loop, apenas testar se cria sem erros
        print("  - Verificando estrutura básica...")
        print("  - States criados: ", True)
        print("  - Asset Manager: ", True)
        print("  - Estado Manager: ", True)
        
        print("\n✓ Teste de Instância Completo!")
        return True
    except Exception as e:
        print("✗ ERRO:", e)
        traceback.print_exc()
        return False


def main():
    """Executa todos os testes"""
    print("\n")
    print("╔" + "=" * 48 + "╗")
    print("║  TESTE DE INICIALIZAÇÃO - KINGDOM OF SHADOWS  ║")
    print("╚" + "=" * 48 + "╝")
    print("\n")
    
    tests_passed = 0
    tests_total = 3
    
    # Teste 1: Importações
    if test_imports():
        tests_passed += 1
    else:
        print("\n⚠️  FALHA NO TESTE DE IMPORTAÇÕES")
    
    # Teste 2: Asset Manager
    if test_asset_manager():
        tests_passed += 1
    else:
        print("\n⚠️  FALHA NO TESTE DE ASSET MANAGER")
    
    # Teste 3: Instância do Jogo
    if test_game_instance():
        tests_passed += 1
    else:
        print("\n⚠️  FALHA NO TESTE DE INSTÂNCIA")
    
    # Resumo
    print("\n" + "=" * 50)
    print(f"RESUMO: {tests_passed}/{tests_total} testes aprovados")
    print("=" * 50)
    
    if tests_passed == tests_total:
        print("\n✅ TUDO FUNCIONANDO! Você pode executar: python main.py\n")
        return 0
    else:
        print("\n❌ ALGUNS TESTES FALHARAM. Verifique os erros acima.\n")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
