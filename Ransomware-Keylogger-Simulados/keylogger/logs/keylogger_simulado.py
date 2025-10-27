#!/usr/bin/env python3
"""
keylogger_simulado.py

SIMULADOR SEGURO baseado no seu código original.
- NÃO usa pynput e NÃO captura teclas reais.
- Lê keylogger/input_stream.txt (linhas simuladas que representam pressionamentos).
- Grava em keylogger/logs/keys.log.
- Pode "simular envio por e-mail" gravando o conteúdo em keylogger/logs/email_outbox_simulated.txt
  se a variável de ambiente SIM_KEYLOG_SEND=1 estiver definida.
- Requer SIM_KEYLOG_CONFIRM=1 para executar.
"""

import os
import sys
from pathlib import Path
from datetime import datetime
from threading import Timer

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "input_stream.txt"
LOG_DIR = BASE_DIR / "logs"
LOG_FILE = LOG_DIR / "keys.log"
OUTBOX_FILE = LOG_DIR / "email_outbox_simulated.txt"

IGNORAR = {
    # mantive os nomes do seu IGNORAR original (adaptados ao formato simulado)
    "shift", "shift_r", "ctrl_l", "ctrl_r", "alt_l", "alt_r", "caps_lock", "cmd"
}

BUFFER_FLUSH_INTERVAL = 5  # segundos para flush no arquivo
EMAIL_SEND_INTERVAL = 60   # intervalo simulado para "envio"

_buffer = []

def check_confirmation():
    if os.getenv("SIM_KEYLOG_CONFIRM") != "1":
        print("EXECUÇÃO BLOQUEADA: defina SIM_KEYLOG_CONFIRM=1 para confirmar que você quer rodar este simulador.")
        print("Ex.: SIM_KEYLOG_CONFIRM=1 python3 keylogger_simulado.py")
        sys.exit(1)

def format_token(token: str) -> str:
    """Mapeia tokens 'especiais' para a formatação parecida com seu código original."""
    token = token.rstrip("\n")
    if token == "<SPACE>":
        return " "
    if token == "<ENTER>":
        return "\n"
    if token == "<TAB>":
        return "\t"
    if token == "<BACKSPACE>":
        return "[BACKSPACE]"
    if token == "<ESC>":
        return " [ESC] "
    if token in IGNORAR:
        return ""  # ignora
    # qualquer outro token é escrito tal qual (ex.: "a", "b", "[Key.tab]" etc.)
    return token

def flush_buffer_to_log():
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    if not _buffer:
        return
    with LOG_FILE.open("a", encoding="utf-8") as f:
        for entry in _buffer:
            f.write(entry)
    print(f"[SIM] {len(_buffer)} entrada(s) gravada(s) em {LOG_FILE}")
    _buffer.clear()
    # re-agendar próximo flush
    Timer(BUFFER_FLUSH_INTERVAL, flush_buffer_to_log).start()

def simulated_send_email():
    """
    Em vez de enviar por SMTP (exfiltração), gravamos o conteúdo em um outbox local
    se SIM_KEYLOG_SEND=1 estiver definido. Isso simula o ato de 'enviar' sem rede.
    """
    if os.getenv("SIM_KEYLOG_SEND") == "1":
        LOG_DIR.mkdir(parents=True, exist_ok=True)
        with OUTBOX_FILE.open("a", encoding="utf-8") as out:
            out.write("=== Simulated email send at " + datetime.utcnow().isoformat() + "Z ===\n")
            # lemos o log atual para simular o corpo do e-mail
            if LOG_FILE.exists():
                out.write(LOG_FILE.read_text(encoding="utf-8"))
            else:
                out.write("[SIM] Sem entradas no log no momento.\n")
            out.write("\n\n")
        print(f"[SIM] Email simulado gravado em {OUTBOX_FILE}")
    # re-agendar envio simulado
    Timer(EMAIL_SEND_INTERVAL, simulated_send_email).start()

def run_simulation():
    # Lê o arquivo de entrada linha por linha; cada linha é uma sequência ou token simulado
    if not INPUT_FILE.exists():
        print(f"Arquivo de entrada simulado não encontrado: {INPUT_FILE}")
        print("Crie keylogger/input_stream.txt com linhas que representem teclas ou frases simuladas.")
        sys.exit(1)

    # iniciar timers de flush e envio simulado
    Timer(BUFFER_FLUSH_INTERVAL, flush_buffer_to_log).start()
    Timer(EMAIL_SEND_INTERVAL, simulated_send_email).start()

    with INPUT_FILE.open("r", encoding="utf-8", errors="ignore") as inp:
        for line in inp:
            token = line.strip()
            formatted = format_token(token)
            if formatted:
                # no seu código original você escrevia direto; aqui acumulamos no buffer
                _buffer.append(formatted)
                # também imprimimos para feedback
                print(f"[SIM] token processado -> {repr(formatted)}")

    # garantir flush final
    if _buffer:
        flush_buffer_to_log()

    print("[SIM] Simulação do keylogger finalizada. Logs em keylogger/logs/")

def main():
    check_confirmation()
    run_simulation()

if __name__ == "__main__":
    main()
