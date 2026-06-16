#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
🏰 BOB - O Agente de Automação & Assistente de Desenvolvimento
Para o projeto Kingdom of Shadows
"""

import os
import sys
import shutil
import subprocess
import datetime
import re

# Cores ANSI para o terminal
COLOR_RESET = "\033[0m"
COLOR_BOLD = "\033[1m"
COLOR_RED = "\033[31m"
COLOR_DARK_RED = "\033[31;2m"
COLOR_GREEN = "\033[32m"
COLOR_YELLOW = "\033[33m"
COLOR_BLUE = "\033[34m"
COLOR_MAGENTA = "\033[35m"
COLOR_CYAN = "\033[36m"
COLOR_GREY = "\033[90m"

# Título do Bob em ASCII
BOB_ASCII = fr"""
{COLOR_RED}{COLOR_BOLD}   ____   ____   ____  
  / __ ) / __ \ / __ ) 
 / __  |/ / / // __  | 
/ /_/ // /_/ // /_/ /  
/_____/ \____//_____/   {COLOR_YELLOW}(Agente de Automação do Reino){COLOR_RESET}
"""

def print_header(title):
    print(f"\n{COLOR_RED}{COLOR_BOLD}=== {title} ==={COLOR_RESET}")

def run_subprocess(cmd, cwd=None):
    """Executa um sub-processo e retorna a saída"""
    try:
        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            cwd=cwd,
            encoding="utf-8",
            env=env
        )
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return -1, "", str(e)

def run_tests():
    """Executa os testes de inicialização do jogo"""
    print_header("Executando Testes de Inicialização")
    print(f"{COLOR_GREY}Iniciando test_initialization.py...{COLOR_RESET}\n")
    
    code, stdout, stderr = run_subprocess("python test_initialization.py")
    
    print(stdout)
    if code != 0:
        print(f"{COLOR_RED}✗ Os testes falharam com código {code}!{COLOR_RESET}")
        if stderr:
            print(f"{COLOR_RED}Erro:{COLOR_RESET}\n{stderr}")
    else:
        print(f"{COLOR_GREEN}✓ Todos os testes foram executados com sucesso!{COLOR_RESET}")

def run_game():
    """Inicia o jogo"""
    print_header("Iniciando Kingdom of Shadows")
    print(f"{COLOR_GREY}Executando main.py...{COLOR_RESET}")
    # Roda em segundo plano/processo separado para não travar o terminal completamente se o usuário preferir
    subprocess.Popen([sys.executable, "main.py"], shell=True)
    print(f"{COLOR_GREEN}✓ O jogo foi iniciado em uma janela separada.{COLOR_RESET}")

def clean_cache():
    """Limpa diretórios de cache do Python"""
    print_header("Limpando Caches e Arquivos Temporários")
    
    count_dirs = 0
    count_files = 0
    
    for root, dirs, files in os.walk(".", topdown=False):
        # Ignorar diretórios como .git ou .gemini
        if ".git" in root or ".gemini" in root:
            continue
            
        for name in files:
            if name.endswith(".pyc") or name.endswith(".pyo"):
                file_path = os.path.join(root, name)
                try:
                    os.remove(file_path)
                    count_files += 1
                except Exception as e:
                    print(f"{COLOR_RED}Erro ao deletar arquivo {file_path}: {e}{COLOR_RESET}")
                    
        for name in dirs:
            if name == "__pycache__":
                dir_path = os.path.join(root, name)
                try:
                    shutil.rmtree(dir_path)
                    count_dirs += 1
                except Exception as e:
                    print(f"{COLOR_RED}Erro ao deletar pasta {dir_path}: {e}{COLOR_RESET}")
                    
    print(f"{COLOR_GREEN}✓ Limpeza concluída!{COLOR_RESET}")
    print(f"  - Pastas '__pycache__' removidas: {count_dirs}")
    print(f"  - Arquivos compilados (.pyc/.pyo) removidos: {count_files}")

def scan_todos():
    """Procura anotações de TODO no código"""
    print_header("Varredura de TODOs no Projeto")
    print(f"{COLOR_GREY}Procurando marcações nos arquivos do projeto...{COLOR_RESET}\n")
    
    todo_pattern = re.compile(r"#\s*(TODO|FIXME|WTF)[:\s]*(.*)", re.IGNORECASE)
    found_any = False
    
    for root, dirs, files in os.walk("."):
        # Ignorar pastas administrativas
        if any(ignored in root for ignored in [".git", ".gemini", "documentos", "assets"]):
            continue
            
        for file in files:
            if file.endswith(".py") or file.endswith(".md"):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        for line_num, line in enumerate(f, 1):
                            match = todo_pattern.search(line)
                            if match:
                                found_any = True
                                tag = match.group(1).upper()
                                content = match.group(2).strip()
                                color = COLOR_YELLOW if tag == "TODO" else COLOR_RED
                                clean_path = file_path.replace(".\\", "").replace("\\", "/")
                                print(f"[{color}{tag}{COLOR_RESET}] {COLOR_CYAN}{clean_path}:{line_num}{COLOR_RESET} - {content}")
                except Exception as e:
                    pass
                    
    if not found_any:
        print(f"{COLOR_GREEN}Nenhum TODO pendente encontrado! O código está limpo.{COLOR_RESET}")

def backup_changes():
    """Identifica arquivos alterados no git e copia para a pasta documentos"""
    print_header("Backup de Alterações para 'documentos'")
    
    # Executa git status
    code, stdout, stderr = run_subprocess("git status --porcelain")
    if code != 0:
        print(f"{COLOR_RED}Erro ao executar git status. Verifique se o git está instalado.{COLOR_RESET}")
        return
        
    lines = stdout.splitlines()
    modified_files = []
    
    for line in lines:
        if len(line) < 4:
            continue
        status = line[:2].strip()
        filepath = line[3:].strip()
        # Se for arquivos em subpastas ou renomeados, trata o caminho
        if " -> " in filepath:
            filepath = filepath.split(" -> ")[-1]
            
        # Ignora arquivos da própria pasta documentos, config do gemini, bob.py, caches
        if (filepath.startswith("documentos") or 
            filepath.startswith(".gemini") or 
            filepath == "bob.py" or 
            "__pycache__" in filepath):
            continue
            
        modified_files.append((status, filepath))
        
    if not modified_files:
        print(f"{COLOR_GREEN}Nenhuma modificação pendente no repositório. Nada para fazer backup.{COLOR_RESET}")
        return
        
    print(f"Arquivos detectados para backup:")
    dest_dir = "documentos"
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        
    copied_count = 0
    for status, filepath in modified_files:
        if not os.path.exists(filepath):
            # Arquivo deletado
            print(f"  - [{COLOR_RED}D{COLOR_RESET}] {filepath} (pulado, pois foi deletado)")
            continue
            
        status_desc = f"{COLOR_YELLOW}M{COLOR_RESET}" if status == "M" else f"{COLOR_GREEN}A{COLOR_RESET}"
        print(f"  - [{status_desc}] {filepath}")
        
        # Destino preservando estrutura
        dest_path = os.path.join(dest_dir, filepath)
        parent_dir = os.path.dirname(dest_path)
        if parent_dir and not os.path.exists(parent_dir):
            os.makedirs(parent_dir)
            
        try:
            shutil.copy2(filepath, dest_path)
            copied_count += 1
        except Exception as e:
            print(f"{COLOR_RED}    Erro ao copiar: {e}{COLOR_RESET}")
            
    # Cria uma nota de log do backup
    log_path = os.path.join(dest_dir, "backup_log.txt")
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open(log_path, "a", encoding="utf-8") as log_file:
            log_file.write(f"\n[{timestamp}] Backup realizado com sucesso:\n")
            for status, filepath in modified_files:
                log_file.write(f"  - [{status}] {filepath}\n")
    except Exception as e:
        pass
        
    print(f"\n{COLOR_GREEN}✓ Backup finalizado! {copied_count} arquivos copiados para a pasta '{dest_dir}'.{COLOR_RESET}")

def show_diagnostics():
    """Mostra estatísticas do projeto"""
    print_header("Diagnósticos do Reino (Kingdom of Shadows)")
    
    total_files = 0
    total_lines = 0
    state_files = []
    system_files = []
    
    for root, dirs, files in os.walk("."):
        if any(ignored in root for ignored in [".git", ".gemini", "documentos", "assets"]):
            continue
        for file in files:
            if file.endswith(".py"):
                total_files += 1
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        lines = len(f.readlines())
                        total_lines += lines
                except:
                    pass
                
                if "states" in root:
                    state_files.append(file)
                elif "systems" in root:
                    system_files.append(file)
                    
    print(f"{COLOR_BOLD}Estrutura de Arquivos:{COLOR_RESET}")
    print(f"  - Total de arquivos Python (.py): {COLOR_CYAN}{total_files}{COLOR_RESET}")
    print(f"  - Total de linhas de código: {COLOR_CYAN}{total_lines}{COLOR_RESET}")
    print(f"  - Estados do Jogo implementados ({len(state_files)}): {COLOR_GREY}{', '.join(state_files)}{COLOR_RESET}")
    print(f"  - Sistemas principais ({len(system_files)}): {COLOR_GREY}{', '.join(system_files)}{COLOR_RESET}")
    
    # Status do Git
    code, stdout, stderr = run_subprocess("git branch --show-current")
    branch = stdout.strip() if code == 0 else "Desconhecida"
    print(f"\n{COLOR_BOLD}Status do Git:{COLOR_RESET}")
    print(f"  - Branch atual: {COLOR_YELLOW}{branch}{COLOR_RESET}")
    
    code, stdout, stderr = run_subprocess("git status -s")
    changes = stdout.strip().split("\n")
    if changes and changes[0]:
        print(f"  - Arquivos pendentes para commit: {COLOR_RED}{len(changes)}{COLOR_RESET}")
    else:
        print(f"  - Repositório local: {COLOR_GREEN}Limpo/Sem modificações pendentes{COLOR_RESET}")

def interactive_menu():
    """Exibe o menu interativo"""
    while True:
        print(BOB_ASCII)
        print(f"Selecione uma tarefa para o cavaleiro {COLOR_BOLD}Bob{COLOR_RESET} realizar:")
        print(f"[{COLOR_YELLOW}1{COLOR_RESET}] Fazer backup dos arquivos alterados para 'documentos'")
        print(f"[{COLOR_YELLOW}2{COLOR_RESET}] Rodar os testes de inicialização do jogo")
        print(f"[{COLOR_YELLOW}3{COLOR_RESET}] Iniciar o jogo (main.py)")
        print(f"[{COLOR_YELLOW}4{COLOR_RESET}] Varrer código em busca de TODOs")
        print(f"[{COLOR_YELLOW}5{COLOR_RESET}] Diagnósticos do projeto & Status Git")
        print(f"[{COLOR_YELLOW}6{COLOR_RESET}] Limpar caches do Python (__pycache__)")
        print(f"[{COLOR_YELLOW}0{COLOR_RESET}] Sair")
        
        try:
            choice = input(f"\n{COLOR_BOLD}Bob > {COLOR_RESET}").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nAté logo, viajante!")
            break
            
        if choice == "1":
            backup_changes()
        elif choice == "2":
            run_tests()
        elif choice == "3":
            run_game()
        elif choice == "4":
            scan_todos()
        elif choice == "5":
            show_diagnostics()
        elif choice == "6":
            clean_cache()
        elif choice == "0" or choice.lower() == "sair" or choice.lower() == "exit":
            print(f"\n{COLOR_RED}Bob retorna para as sombras. Até logo!{COLOR_RESET}")
            break
        else:
            print(f"{COLOR_RED}Opção inválida! Escolha um número de 0 a 6.{COLOR_RESET}")
            
        input(f"\nPressione {COLOR_BOLD}Enter{COLOR_RESET} para voltar ao menu...")
        # Limpar tela (opcional, mas deixa elegante)
        os.system('cls' if os.name == 'nt' else 'clear')

if __name__ == "__main__":
    if len(sys.argv) > 1:
        arg = sys.argv[1].lower()
        if arg == "backup":
            backup_changes()
        elif arg == "test" or arg == "tests":
            run_tests()
        elif arg == "run":
            run_game()
        elif arg == "todo" or arg == "todos":
            scan_todos()
        elif arg == "diag" or arg == "stats":
            show_diagnostics()
        elif arg == "clean":
            clean_cache()
        else:
            print(f"Uso: python bob.py [backup | test | run | todo | diag | clean]")
    else:
        # Habilitar suporte a cores no Windows se necessário
        if os.name == 'nt':
            os.system('')
        interactive_menu()
