#!/usr/bin/env python3
"""
safe_run_keylog.py

Wrapper para rodar keylogger_simulado.py de modo controlado.
"""

import os
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).parent / "keylogger_simulado.py"

def main():
    if os.getenv("SIM_KEYLOG_CONFIRM") != "1":
        print("Para proteger contra execução acidental, defina:")
        print("  SIM_KEYLOG_CONFIRM=1")
        print("Exemplo (Linux/macOS): SIM_KEYLOG_CONFIRM=1 python3 keylogger/safe_run_keylog.py")
        sys.exit(1)

    if not SCRIPT.exists():
        print(f"Arquivo {SCRIPT} não encontrado.")
        sys.exit(1)

    print("Aviso: isto é apenas uma SIMULAÇÃO segura — não captura teclas reais nem envia e-mails reais.")
    print("Pressione Enter para continuar ou Ctrl+C para cancelar.")
    try:
        input()
    except KeyboardInterrupt:
        print("\nExecução cancelada.")
        sys.exit(1)

    subprocess.run([sys.executable, str(SCRIPT)])

if __name__ == "__main__":
    main()
