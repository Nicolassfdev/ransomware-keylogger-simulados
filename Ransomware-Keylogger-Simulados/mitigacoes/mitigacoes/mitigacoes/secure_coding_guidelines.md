# Secure Coding Guidelines (Recomendações gerais)

## Objetivo
Evitar introduzir vetores de ataque no código e transformar trechos sensíveis em simulações quando apropriado.

---

## Princípios
- **Nunca guarde segredos em código**: use variáveis de ambiente, cofre de segredos (Vault, AWS Secrets Manager).
- **Valide toda entrada**: mesmo dados internos devem ser validados antes de uso.
- **Trate exceções**: evitar falhas silenciosas que deixam o sistema em estado inconsistente.
- **Least privilege**: processos e scripts devem rodar com permissões mínimas.
- **Auditoria e logs**: logs suficientes para auditoria mas sem vazamento de dados sensíveis (sanitizar PII).

---

## Especificamente para código sensível (ex.: keyloggers, crypto, exfiltração)
- **Substituir captura real por simulações** em ambientes de estudo: ler de arquivos de input simulado.
- **Evitar envio real de dados** durante testes — ao invés disso, gravar em outbox local.
- **Exigir confirmação explícita** via variável de ambiente para executar código que altera múltiplos arquivos ou redes.
- **Limitar escopo**: scripts que manipulam arquivos devem operar apenas em diretório sandbox (`test_files/`).
- **Documentar riscos** no README e criar uma pasta `mitigacoes/`.

---

## Checklist de revisão de PR
- [ ] Nenhum segredo em texto claro.
- [ ] Variáveis de ambiente documentadas.
- [ ] Operações destrutivas limitadas a sandbox em desenvolvimento.
- [ ] Logging adequado e sem PII.
- [ ] Testes unitários/integrados para funções críticas.
- [ ] Código revisado por pelo menos 1 outro desenvolvedor.

---

## Ferramentas recomendadas
- Linters (pylint, flake8)
- Scanners de segredo (GitLeaks, truffleHog)
- SAST (Bandit para Python)
