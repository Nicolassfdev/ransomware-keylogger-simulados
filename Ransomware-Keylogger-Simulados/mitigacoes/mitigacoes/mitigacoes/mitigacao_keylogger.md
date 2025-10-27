# Mitigação — Keylogger

## Resumo
Um keylogger captura pressionamentos de tecla e pode exfiltrar credenciais e dados sensíveis. Este documento lista controles preventivos, sinais de detecção, procedimentos de contenção e recuperação.

---

## Prevenção (Hardening)
- **Política de endpoint**: implemente controles de aplicação (AppLocker, Software Restriction Policies) que só permitam executáveis e scripts assinados/validados.
- **EDR / Anti‑malware**: mantenha EDR/AV atualizados com heurísticas e assinaturas; habilite detecção comportamental.
- **Least privilege**: não conceda permissões administrativas desnecessárias a usuários e serviços.
- **Bloqueio de dispositivos de entrada/driver**: restringir instalação de drivers não autorizados.
- **Políticas de rede**: segmentação para impedir que endpoints comprometam servidores críticos; bloquear servidores SMTP externos de endpoints que não precisam enviar e‑mail.
- **Política de segredo**: proíba armazenar senhas em texto claro; use gerenciadores de segredos.
- **Treinamento**: conscientização de engenharia social e phishing — muitos keyloggers entram via spear‑phishing.

---

## Detecção (Sinais/IOC)
- **Criação/escrita de logs incomuns**: arquivos de log recém‑criados em diretórios de usuário (ex.: `AppData`, `/tmp`, pastas de perfil) ou nomes suspeitos (`keys.log`, `input_stream.txt` em locais estranhos).
- **Processos que leem dispositivos de entrada**: processos que acessam APIs de teclado/driver com frequência.
- **Leitura/escrita intensiva de arquivos pequenos**: muitos writes pequenos e frequentes.
- **Conexões de saída suspeitas**: conexões SMTP/HTTP/HTTPS para domínios estranhos a horários incomuns (picos noturnos).
- **Alterações em ferramentas de administração remota**: novos serviços ou scheduled tasks/crontabs.
- **Alertas do EDR**: hooks na API de entrada, keylogging API usage, suspicious injection hooks.

---

## Procedimento de Contenção (imediato)
1. **Isolar host**: desconectar da rede (airplane mode / retirar cabo) para evitar exfiltração.
2. **Preservar evidências**: copiar imagens de memória e logs do host para armazenamento seguro; não desligar o sistema abruptamente (a menos que indicado pelo IR).
3. **Capturar lista de processos**: (`ps aux`, `tasklist`, `Get-Process`) e conexões de rede (`netstat -ano`, `ss -tunap`).
4. **Bloquear conta/credenciais comprometidas**: rotacionar credenciais locais e no AD se houver suspeita de comprometimento.
5. **Desabilitar mecanismos de persistência**: remover scheduled tasks, serviços e entradas de inicialização identificadas como maliciosas (após coleta de evidências).

---

## Erradicação e Recuperação
- **Remover binários maliciosos**: só após coleta de evidências e validação do IR.
- **Restaurar a partir de backup**: se arquivos legítimos foram modificados, restaurar versões conhecidas boas.
- **Verificar endpoints relacionados**: escanear outros hosts que compartilham mesmas credenciais ou rede.
- **Rotacionar credenciais**: senhas locais, tokens e chaves possivelmente comprometidas.
- **Revisão pós-incidente**: lições aprendidas, ajustar regras de EDR, onboarding/outbound rules.

---

## Logs e Artefatos a coletar
- `procmon` / EDR artifacts
- `tasklist` / `ps aux`
- `netstat -ano` / `ss -tunap`
- Arquivos em `AppData`, `~/.config`, `/tmp`, diretórios de usuário
- Timelines de logs do SIEM, VPN e proxy

---

## Checklist de auditoria preventiva
- [ ] EDR habilitado e atualizado em 100% dos endpoints.
- [ ] Políticas de AppLocker / SRP aplicadas.
- [ ] Backups recentes e testados.
- [ ] Regras de firewall para bloquear exfiltração de endpoints.
- [ ] Treinamento de usuários realizado nos últimos 6 meses.
