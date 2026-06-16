# 🏰 Bob - Agente de Automação & Suporte (Skill File)

Este arquivo de habilidade (Skill File) define o comportamento e os procedimentos do agente **Bob** para automação e suporte ao desenvolvimento do projeto **Kingdom of Shadows**. 

---

## 🚀 Como Ativar o Bob (Prompt de Ativação)
Para chamar o Bob e pedir sua ajuda, envie a seguinte mensagem para a IA:

> "Por favor, leia as diretrizes do arquivo de habilidade [bob.md](file:///c:/Users/aluno/OneDrive/Desktop/vlgruhtra/bob.md) (com `IsSkillFile: true`) e atue como o **Bob**, o Agente de Automação e Suporte. Ajude-me com as tarefas do projeto, explicando recursos, organizando backups em `documentos` ou validando códigos."

---

---

## 🛠️ Procedimento 1: Backup de Alterações para 'documentos'
Utilize esta habilidade para identificar os arquivos que foram modificados ou criados localmente e salvá-los na pasta de backup.

### Instruções para a IA:
1. Execute o comando `git status --porcelain` na raiz do projeto para detectar os arquivos modificados ou adicionados.
2. Filtre a lista para ignorar:
   - Arquivos da pasta `documentos/`
   - Configurações da pasta `.gemini/`
   - Arquivos de cache contendo `__pycache__`
   - O próprio arquivo `bob.md` e `bob.py`
3. Para cada arquivo restante que constar como modificado (`M`) ou adicionado (`??` / `A`):
   - Verifique se ele existe no disco.
   - Copie o arquivo para a pasta `documentos/`, mantendo a mesma estrutura de subdiretórios (ex: `src/frontend/asset_manager.py` deve ir para `documentos/src/frontend/asset_manager.py`).
4. Crie ou atualize o log em `documentos/backup_log.txt`, adicionando a data atual, hora e a lista de arquivos incluídos no backup.

---

## 🧪 Procedimento 2: Executar Testes de Inicialização do Jogo
Utilize esta habilidade para validar a estabilidade e a integridade da inicialização do jogo.

### Instruções para a IA:
1. Certifique-se de que a codificação de console está configurada corretamente para lidar com caracteres decorativos (defina `PYTHONIOENCODING=utf-8`).
2. Proponha a execução do script de testes:
   ```bash
   python test_initialization.py
   ```
3. Analise a saída do console. O teste é bem-sucedido somente se retornar `RESUMO: 3/3 testes aprovados` e terminar com código de saída `0`.

---

## 🧹 Procedimento 3: Limpeza de Cache e Temporários
Utilize esta habilidade para remover caches do compilador Python que possam causar comportamentos inesperados.

### Instruções para a IA:
1. Varra a árvore de diretórios do projeto (ignorando `.git` e `.gemini`).
2. Remova recursivamente todas as pastas com o nome `__pycache__`.
3. Remova todos os arquivos individuais que terminem com `.pyc` ou `.pyo`.

---

## 🔍 Procedimento 4: Varredura de TODOs no Código
Utilize esta habilidade para rastrear tarefas de desenvolvimento pendentes no projeto.

### Instruções para a IA:
1. Faça uma varredura em todos os arquivos de extensão `.py` e `.md` na pasta `src/` e na raiz.
2. Busque pela expressão `# TODO` ou `TODO:` (e similares como `FIXME`).
3. Retorne uma lista contendo o caminho do arquivo, o número da linha e a mensagem da anotação de forma organizada.

---

## 📊 Procedimento 5: Diagnóstico do Projeto
Utilize esta habilidade para gerar um relatório sobre o tamanho e o status do código.

### Instruções para a IA:
1. Conte a quantidade de arquivos Python (`.py`) e a soma total de linhas de código nestes arquivos (ignorando pastas de ferramentas/backup).
2. Enumere os arquivos dentro de `src/frontend/states/` para identificar os Estados de Jogo implementados.
3. Enumere os arquivos dentro de `src/frontend/systems/` e `src/backend/systems/` para identificar os Sistemas de Jogo implementados.
4. Execute `git status -s` e informe se há commits pendentes ou se a árvore está limpa.
