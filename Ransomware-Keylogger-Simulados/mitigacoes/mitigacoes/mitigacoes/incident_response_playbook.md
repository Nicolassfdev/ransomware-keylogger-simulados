# Incident Response Playbook (Resumo prático)

## Objetivo
Guia rápido de ações a executar ao identificar um possível incidente relacionado a keylogger ou ransomware.

---

## 1) Identificação
- Recebeu alerta do EDR / usuário relatou comportamento estranho / detecção por SIEM.
- Verifique timestamps, host afetado e IOCs iniciais.

---

## 2) Contenção inicial
- Isolar o host (rede).
- Coletar evidências primárias:
  - `tasklist` / `ps aux`
  - `netstat -ano` / `ss -tunap`
  - arquivos suspeitos (listar timestamps, hashes)
  - logs do EDR/SIEM
- Não realizar alterações que possam destruir evidências.

---

## 3) Erradicação
- Remover binários maliciosos e mecanismos de persistência (após captura).
- Aplicar patches e correções necessárias.
- Revogar/rotacionar credenciais comprometidas.

---

## 4) Recuperação
- Restaurar a partir de backups verificados.
- Monitorar host e rede após restauração por período estendido.
- Revalidar integridade dos sistemas.

---

## 5) Pós-incidente
- Realizar análise root cause (como entrou).
- Atualizar regras de prevenção e detecção (EDR, firewall, SIEM).
- Atualizar documentação e treinar equipe.

---

## Artefatos e evidências a preservar
- Dumps de memória
- Binários suspeitos (hash + cópia)
- Logs de rede e sistema
- Lista de processos e usuários ativos no momento do incidente

---

## Comunicação
- Notificar stakeholders internos (TI, segurança, jurídico) de acordo com política.
- Se necessário, notificar autoridades competentes conforme exigência legal/regulamentar.
