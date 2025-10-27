#!/usr/bin/env python3
"""
ransomware_simulado.py

VERSÃO SEGURA (SIMULADA) 
- Não usa cryptography.Fernet.
- Não altera os arquivos originais.
- Atua apenas sobre a pasta ./test_files/
- Requer SIM_RANSOM_CONFIRM=1 para executar.
"""

import os
import sys
import uuid
from pathlib import Path
from shutil import copy2

SANDBOX_DIR = Path("test_files")
SIMULATED_KEY_FILE = Path("chave_simulada.key")
RANSOM_NOTE = SANDBOX_DIR / "LEIA_ISSO_SIMULADO.txt"

def check_confirmation():
    if os.getenv("SIM_RANSOM_CONFIRM") != "1":
        print("EXECUÇÃO BLOQUEADA: defina SIM_RANSOM_CONFIRM=1 para confirmar que você quer rodar esta simulação.")
        print("Ex.: SIM_RANSOM_CONFIRM=1 python3 ransomware_simulado.py")
        sys.exit(1)

def gerar_chave_simulada():
    # Em vez de gerar uma chave real, gravamos um identificador simulado.
    chave = uuid.uuid4().hex.encode("utf-8")
    with SIMULATED_KEY_FILE.open("wb") as f:
        f.write(chave)
    print(f"[SIM] chave simulada criada: {SIMULATED_KEY_FILE}")

def encontrar_arquivos(diretorio: Path):
    lista = []
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            # excluir arquivos de simulação e chaves
            if nome == RANSOM_NOTE.name or nome.endswith(".SIMULATED_ENCRYPTED") or nome.endswith(".key"):
                continue
            caminho = Path(raiz) / nome
            lista.append(caminho)
    return lista

def simulate_encrypt_file(orig_path: Path):
    # Copia o arquivo para um novo arquivo com sufixo .SIMULATED_ENCRYPTED
    target = orig_path.with_suffix(orig_path.suffix + ".SIMULATED_ENCRYPTED")
    copy2(orig_path, target)
    # Sobrescrevemos o conteúdo do arquivo copiado com um cabeçalho simulado (não alteramos o original)
    with target.open("w", encoding="utf-8", errors="ignore") as fout:
        fout.write(f"--- SIMULATED ENCRYPTED FILE FOR: {orig_path.name} ---\n")
        fout.write("Este arquivo foi criado pela simulação de ransomware (conteúdo original removido por segurança).\n")
    print(f"[SIM] criado: {target.name}")

def criar_mensagem_resgate_simulada():
    SANDBOX_DIR.mkdir(parents=True, exist_ok=True)
    with RANSOM_NOTE.open("w", encoding="utf-8") as f:
        f.write("=== LEIA ISSO (SIMULADO) ===\n")
        f.write("Seus arquivos foram 'simulados' como criptografados.\n")
        f.write("Isto é uma nota de resgate SIMULADA para fins de teste.\n")
        f.write("Não pague nada. Isto NÃO é um ataque real.\n")
    print(f"[SIM] nota de resgate criada: {RANSOM_NOTE}")

def main():
    check_confirmation()
    if not SANDBOX_DIR.exists():
        print(f"Pasta de sandbox não encontrada: {SANDBOX_DIR}")
        print("Crie a pasta e coloque arquivos de teste nela antes de rodar.")
        sys.exit(1)

    gerar_chave_simulada()
    arquivos = encontrar_arquivos(SANDBOX_DIR)
    if not arquivos:
        print("[SIM] Nenhum arquivo a simular na pasta test_files/.")
        sys.exit(0)

    print(f"[SIM] Encontrados {len(arquivos)} arquivo(s) — iniciando simulação.")
    for arquivo in arquivos:
        simulate_encrypt_file(Path(arquivo))

    criar_mensagem_resgate_simulada()
    print("[SIM] Simulação finalizada. Para limpar, remova arquivos *.SIMULATED_ENCRYPTED e LEIA_ISSO_SIMULADO.txt")

if __name__ == "__main__":
    main()
