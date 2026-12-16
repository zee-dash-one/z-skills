# z-cron — Orquestração de Agentes CLI com Cota e Rate Limit

Sistema completo para execução controlada de agentes LLM (Codex, Gemini, agy, Claude, OpenCode) via CRON, com:

- **Cota periódica** (mensal/semanal/diária) por agente
- **Rate limiting** (janelas 1min/30min) por API
- **Fallback automático** (LLM1 → LLM2 → LLM3)
- **Notificações** via OpenCode (portal + sininho)
- **Auditoria completa** (logs estruturados)

## Agentes Suportados

| Agente | Comando | Modelo Padrão | Cota | Rate Limit |
|--------|---------|---------------|------|------------|
| **Codex** | `codex exec` | GPT-6-Luna | 1.000 req/mês | 5 req/min, 100/30min |
| **Gemini CLI** | `gemini -p` | 3.8 Flash / 2.5 Pro | 1.5M tokens/dia | 5 req/min, 100/30min |
| **agy** | `agy --print` | 3.8 Flash / Sonnet 4 | 2M tokens/semana | 10 req/min, 200/30min |
| **Claude Code** | `claude -p` | Sonnet 4 | 500k tokens/semana | 10 req/min, 200/30min |
| **OpenCode** | `opencode` | Local | Ilimitado | Ilimitado |

## Instalação

```bash
# Clone
git clone git@github.com:z-one/z-cron.git
cd z-cron

# Torne executáveis
chmod +x scripts/*.sh

# Configure paths no agent-fallback.sh se necessário
# Edite FALLBACK_LOG, CONTROL, RATE se não usar /opt/data/MALICE/
```

## Uso Rápido

### Execução única com fallback
```bash
# Tarefa leve Codex
./scripts/agent-fallback.sh codex-light 200 "Responda apenas: OK"

# Análise de logs Gemini
./scripts/agent-fallback.sh gemini-light 500 "Analise /var/log/syslog..."

# Refatoração pesada
./scripts/agent-fallback.sh codex-heavy 50000 "Refatore o arquivo X..."
```

### Integração com CRON (OpenCode recomendado)

```json
{
  "id": "weekly-refactor",
  "schedule": "0 2 * * 3",
  "command": "timeout 600s /caminho/z-cron/scripts/agent-fallback.sh codex-heavy 50000 'Leia arquivo X. Refatore.' >> /var/log/refactor.log 2>&1",
  "notify_on": "always"
}
```

### CRONs de Reset Automático
```bash
# Adicione ao crontab do usuário que roda os agentes
5 0 * * *     /caminho/z-cron/scripts/agent-cron-reset.sh daily
10 0 * * 1    /caminho/z-cron/scripts/agent-cron-reset.sh weekly
15 14 8 * *   /caminho/z-cron/scripts/agent-cron-reset.sh monthly
```

## Arquitetura

```
z-cron/
├── scripts/
│   ├── agent-control.sh      # Cota periódica (check/reserve/release/status)
│   ├── rate-limiter.sh       # Rate limit janelas 1m/30m (check/record/wait)
│   ├── agent-run.sh          # Execução unificada (cota + rate + exec)
│   ├── agent-fallback.sh     # Fallback LLM1→LLM2→LLM3 + notificação
│   └── agent-cron-reset.sh   # Reset automático contadores
├── config/
│   ├── fallback-chains.conf  # Cadeias de fallback por tipo
│   └── rate-limits.conf      # Limites de rate por agente
├── docs/
│   └── AGENTS.md             # Documentação completa compartilhada
└── logs/                     # Logs de execução (criado automaticamente)
```

## Tipos de Tarefa e Fallbacks

| Tipo | LLM1 | LLM2 | LLM3 |
|------|------|------|------|
| `codex-heavy` | Codex (GPT-6-Luna) | agy (Sonnet 4) | Gemini (2.5 Pro) |
| `codex-light` | Codex (GPT-6-Luna) | Gemini (3.8 Flash) | agy (Gemini 4 Argon) |
| `gemini-light` | Gemini (3.8 Flash) | Codex (GPT-6-Luna) | agy (Gemini 4 Argon) |
| `gemini-pro` | Gemini (2.5 Pro) | agy (Sonnet 4) | Codex (GPT-6-Luna) |
| `agy-light` | agy (3.8 Flash) | Gemini (3.8 Flash) | Codex (GPT-6-Luna) |
| `agy-heavy` | agy (Sonnet 4) | Gemini (2.5 Pro) | Codex (GPT-6-Luna) |
| `claude-light` | Claude (Sonnet 4) | agy (Sonnet 4) | Gemini (3.8 Flash) |
| `claude-heavy` | Claude (Sonnet 4) | agy (Sonnet 4) | Gemini (2.5 Pro) |

## Verificação de Status

```bash
# Cotas
./scripts/agent-control.sh status

# Rate limits
./scripts/rate-limiter.sh status

# Logs de fallback
cat /opt/data/MALICE/logs/agent-fallback.log
```

## Notificações

Falhas totais (3 fallbacks) disparam notificação via OpenCode:
- Portal: `https://seu-server/` → sino
- Inclui: tipo de tarefa, cadeia tentada, prompt, status de cotas

## Requisitos

- Bash 4+
- Agentes instalados: `codex`, `gemini`, `agy`, `claude`, `opencode`
- OpenCode para notificações (opcional, mas recomendado)
- `sqlite3` para consultar notificações OpenCode

## Licença

Projeto interno z-one. Uso restrito ao ecossistema z-server-01.