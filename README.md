# Kingdom of Shadows
## Medieval Dark Fantasy 2D Adventure Game

Um jogo 2D de aventura medieval em pixel art inspirado em Terraria, com ambientação Dark Fantasy.

### 📋 Descrição do Projeto

**Kingdom of Shadows** é um jogo de aventura em 2D onde você controla um cavaleiro medieval que embarca em uma jornada por um reino sombrio repleto de mistérios, criaturas mitológicas e castelos esquecidos. Explore um mundo vasto, complete missões épicas, enfrente chefes lendários e restaure a honra de um reino corrompido pelas trevas.

### 🎮 Recursos Implementados

#### Menu Principal
- Interface elegante com cores **preto e vermelho escuro**
- Animações de fogo e brasas flutuando no fundo
- Iluminação dinâmica e atmosfera sombria
- Opções: Jogar, Criação de Personagem, Configurações, Sair

#### Criação de Personagem
- Personalização completa do cavaleiro:
  - 3 tipos de capacetes
  - 3 tipos de armaduras (leve, média, pesada)
  - 3 tipos de escudos
  - 2 tipos de capas
  - 2 tipos de botas
  - 2 tipos de luvas
- Nome personalizável
- Preview em tempo real do personagem

#### Cutscene de Introdução
- Cinematografia épica com várias cenas:
  - Castelo em ruínas
  - Florestas envoltas em neblina
  - Espada fincada em uma colina
  - Dragões voando
  - Cavaleiro observando sob lua vermelha
- Frase central: "A espada carrega o aço, mas a honra carrega o golpe"
- Efeitos de partículas (fogo e cinzas)

#### Mundo do Jogo
- Mapa grande e explorável (3200x800)
- Múltiplas regiões com temas diferentes
- Sistema de dia/noite dinâmico
- Câmera que segue o jogador
- Plataformas flutuantes para exploração vertical

#### Sistema de Combate
- Movimento e pulo fluidos
- Sistema de ataque básico (SPACE)
- Esquiva/Dodge (E)
- Regeneração de stamina e mana
- Projéteis e efeitos de combate

#### NPCs e Diálogos
- Mercador - vende itens e equipamentos
- Ferreiro - forja armas e armaduras
- Mago - ensina magia elemental
- Princesa - oferece quests importantes
- Sistema de diálogo interativo com múltiplas fases

#### Sistema de Quests
- Quest principal: Derrotar o Senhor das Sombras
- Side quests:
  - Dragão Carmesim (Montanhas geladas)
  - Bruxa da Lua Sangrenta (Pântanos obscuros)
  - Rei Espectral (Castelo abandonado)
- Rastreamento de progresso
- Recompensas de XP e ouro

#### Interface do Usuário
- Barras de Vida, Stamina e Mana
- Nível e Experiência
- Contador de Ouro
- Minimap em tempo real
- Mostra arma equipada
- Menu de pausa funcional
- Instruções contextuais

#### Sistema de Partículas
- Fogo fluido (menu principal e mundo)
- Cinzas e neblina
- Efeitos mágicos
- Partículas de combate

#### Inimigos e IA
- Dragões básicos com IA de patrulha
- Detecção e perseguição de jogador
- Sistema de ataque com cooldown
- Fácil expansão para mais tipos de inimigos

### 🎨 Estética Visual

- **Estilo**: Pixel Art inspirado em Terraria
- **Paleta de Cores**: Preto, vermelho escuro, cinza e prata
- **Tema**: Dark Fantasy Medieval
- **Efeitos**: Névoa volumétrica, iluminação dinâmica, ciclo dia/noite

### ⌨️ Controles

- **A/D**: Mover esquerda/direita
- **W**: Pular
- **SPACE**: Atacar
- **E**: Esquiva/Dodge
- **SPACE/ESC**: Pular cutscene
- **ESC**: Pausar/Menu principal
- **UP/DOWN**: Navegar menus
- **ENTER**: Selecionar opção
- **SPACE**: Interagir com NPCs
- **ENTER**: Próximo diálogo
- **N**: Editar nome (criação de personagem)

### 📦 Instalação e Execução

#### Pré-requisitos
- Python 3.7+
- Pip (gerenciador de pacotes Python)

#### Passo 1: Clonar/Extrair o Projeto
```bash
cd vlgruhtra
```

#### Passo 2: Instalar Dependências
```bash
pip install -r requirements.txt
```

#### Passo 3: Executar o Jogo
```bash
python main.py
```

Ou no Windows:
```bash
python main.py
```

### 🏗️ Estrutura do Projeto

```
vlgruhtra/
├── main.py                      # Ponto de entrada
├── config.py                    # Configurações globais
├── requirements.txt             # Dependências do Python
├── src/
│   ├── game.py                 # Motor principal do jogo
│   ├── asset_manager.py        # Gerenciador de assets
│   ├── states/
│   │   ├── state_manager.py    # Gerenciador de estados
│   │   ├── menu_state.py       # Estado do menu principal
│   │   ├── character_creation_state.py  # Criação de personagem
│   │   ├── cutscene_state.py   # Cutscene de introdução
│   │   ├── game_state.py       # Estado de gameplay
│   │   └── settings_state.py   # Estado de configurações
│   └── systems/
│       ├── particle_system.py  # Sistema de partículas
│       ├── entity_system.py    # Jogador, inimigos, entidades
│       ├── ui_system.py        # Interface do usuário
│       ├── npc_system.py       # NPCs e diálogos
│       ├── combat_system.py    # Sistema de combate
│       └── quest_system.py     # Sistema de missões
├── assets/
│   ├── sprites/
│   │   └── ui/
│   └── audio/
└── README.md
```

### 🚀 Próximos Passos (Expansões Futuras)

- [ ] Carregar sprites de arquivo (em vez de criados programaticamente)
- [ ] Adicionar sons e música orquestral sombria
- [ ] Implementar mais tipos de inimigos mitológicos
- [ ] Bosses épicos com fases diferentes
- [ ] Sistema de loot e equipamento
- [ ] Poções e consumíveis
- [ ] Mapa procedural ou carregamento de níveis
- [ ] Mais biomas e regiões exploráveis
- [ ] Sistema de magia mais completo
- [ ] Sistema de progressão de personagem
- [ ] Cinematics melhoradas
- [ ] Cutscenes adicionais
- [ ] Novos NPCs e missões
- [ ] Sistema de salvamento/carregamento

### 🎯 Objetivo Principal do Jogo

Você é um cavaleiro medieval que deve restaurar a honra de um reino corrompido pelas trevas. Explore um mundo vasto, complete missões épicas, enfrente criaturas lendárias e derrotadores chefes para devolver a paz ao mundo.

### 📝 Notas de Desenvolvimento

- O jogo usa **Pygame** para renderização 2D
- Gerenciamento de estados para transições suaves entre telas
- Sistema de partículas para efeitos visuais
- IA básica para inimigos
- Sprites criados programaticamente (podem ser substituídos por imagens)
- Código modular e extensível

### 🤝 Contribuições

Este é um projeto de demonstração. Sinta-se livre para expandir e melhorar!

### 📄 Licença

Este projeto é fornecido como está para fins educacionais.

---

**Desenvolvido com ❤️ para fãs de Dark Fantasy e Pixel Art**

## Instruções de Troubleshooting

### Problema: "ModuleNotFoundError: No module named 'pygame'"
**Solução**: Execute `pip install pygame` no terminal

### Problema: Jogo não inicia
**Solução**: Certifique-se de que Python 3.7+ está instalado: `python --version`

### Problema: Baixa performance
**Solução**: Reduza o `MAX_PARTICLES` em `config.py` ou aumente o `FPS`

### Problema: Nenhum som
**Solução**: O sistema de áudio está implementado mas sem arquivos de áudio ainda. Adicione arquivos `.wav` na pasta `assets/audio/`
