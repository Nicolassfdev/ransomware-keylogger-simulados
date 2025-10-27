# Mitigação — Ransomware

## Resumo
Ransomware pode criptografar dados críticos e interromper operações. Este documento cobre prevenção, detecção, contenção e recuperação.

---

## Prevenção (Hardening)
- **Backups imutáveis e offline**: manter cópias de backup offline e/ou com retenção imutável (WORM).
- **Segmentação de rede**: limitar o movimento lateral; microsegmentação entre usuários, servidores e backups.
- **Patches regulares**: aplicar correções em OS, aplicações e serviços expostos.
- **Least privilege & MFA**: reduzir privilégios e exigir MFA para acesso remoto e administrativo.
- **EDR/IDS**: habilitar prevenção de execução de código não autorizado e detecção de comportamento massivo de I/O.
- **Remote Desktop**: restringir RDP/SMB e monitorar acessos; usar jump hosts gerenciados.

---

## Detecção (Sinais/IOC)
- **Criação massiva de arquivos**: avalanche de writes e renomeações em curtos intervalos.
- **Extensões anômalas**: presença de novas extensões (ex.: `.encrypted`, `.locked`) em múltiplos diretórios.
- **Processos que leem e escrevem muitos arquivos**: alto uso de I/O por processos não esperados.
- **Picos de CPU/disk por processos desconhecidos**.
- **Alterações em snapshots/backups**: backups corrompidos ou apagados.
- **Registros de comando de administração**: contas que executaram ferramentas de compressão/criptografia.

---

## Contenção (imediato)
1. **Isolar segmentos afetados**: remover do switch/vLAN ou bloquear sub‑rede.
2. **Preservar backups**: desligar quaisquer conexões que possam permitir cifrar backups.
3. **Desligar servidores críticos (se necessário)**: quando a criptografia está em andamento, desligar pode evitar propagação (avaliar com IR).
4. **Bloquear contas comprometidas**: reset de senhas e revogação de chaves.
5. **Identificar vetor inicial**: logs de e‑mail, gateway, VPN, RDP.

---

## Erradicação e Recuperação
- **Restaurar de backups limpos**: priorizar restauração de sistemas de suporte essenciais (AD, backup servers).
- **Atualizar e reforçar controles**: corrigir vulnerabilidades exploradas, fortalecer registros e monitoramento.
- **Revisão de credenciais**: rotacionar credenciais privilegiadas.
- **Testes de integridade**: validar que os dados restaurados não contêm backdoors.

---

## Logs e Artefatos a coletar
- Snapshots de máquina e memória
- Logs do SIEM (I/O, process creation, network)
- Registros de backup
- Lista de contas que fizeram alterações no período do incidente

---

## Plano de continuidade
- Documente dependências críticas e ordens de restauração.
- Treine times para executar a recuperação de forma coordenada.
- Realize exercícios de tabletop e restore regularmente.

---

## Checklist rápido
- [ ] Backups imutáveis em mais de 1 localização.
- [ ] EDR com bloqueio de execução habilitado.
- [ ] Políticas de acesso remoto revisadas.
- [ ] Inventário de ativos e dependências críticas atualizado.
