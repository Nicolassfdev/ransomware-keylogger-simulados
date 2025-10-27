#!/usr/bin/env python3
"""
safe_run_ransom.py

Wrapper seguro que executa ransomware_simulado.py apenas se SIM_RANSOM_CONFIRM=1.
"""

import os
import subprocess
import sys
from pathlib import Path

SCRIPT = "ransomware_simulado.py"

def main():
    if os.getenv("SIM_RANSOM_CONFIRM") != "1":
        print("Para proteger contra execução acidental, defina a variável de ambiente:")
        print("  SIM_RANSOM_CONFIRM=1")
        print("Exemplo (Linux/macOS): SIM_RANSOM_CONFIRM=1 python3 safe_run_ransom.py")
        sys.exit(1)

    if not Path(SCRIPT).exists():
        print(f"Arquivo {SCRIPT} não encontrado no diretório atual.")
        sys.exit(1)

    print("Aviso: isso é apenas uma SIMULAÇÃO segura que atua apenas em ./test_files.")
    print("Pressione Enter para continuar ou Ctrl+C para cancelar.")
    try:
        input()
    except KeyboardInterrupt:
        print("\nExecução cancelada.")
        sys.exit(1)

    subprocess.run([sys.executable, SCRIPT])

if __name__ == "__main__":
    main()
