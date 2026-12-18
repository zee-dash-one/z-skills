---
name: moonshot-ai
description: Use Moonshot AI (Kimi) para modelos de longo contexto (1M+ tokens) com free tier generoso.
---
# Moonshot AI (Kimi) — Longo Contexto 1M+ Tokens (Free Tier Generoso)

## Acesso
- **URL:** https://platform.moonshot.cn (China) / https://api.moonshot.ai (Global)
- **Login:** Email / Phone
- **API Key:** Console → API Keys
- **Free tier:** $10-15 créditos/mês + **Kimi free** (modelos base)
- **Endpoint:** `https://api.moonshot.ai/v1` (OpenAI-compatible)
- **Python SDK:** `pip install openai` (usa OpenAI SDK)

## Modelos Principais
| Modelo | Tipo | Contexto | Custo (1M tokens) | Destaque |
|--------|------|----------|-------------------|----------|
| `kimi-k2-0711-preview` | Chat | 1M tokens | Free / ~$0.30 | Flagship, raciocínio forte |
| `kimi-k2-0905-preview` | Chat | 1M tokens | ~$0.30 | Versão atualizada |
| `moonshot-v1-8k` | Chat | 8K | Free / ~$0.06 | Legado, barato |
| `moonshot-v1-32k` | Chat | 32K | Free / ~$0.12 | Legado |
| `moonshot-v1-128k` | Chat | 128K | Free / ~$0.15 | Legado |

## Uso (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.moonshot.ai/v1",
    api_key="sk_seu_token"
)

# Kimi K2 - 1M contexto
response = client.chat.completions.create(
    model="kimi-k2-0711-preview",
    messages=[
        {"role": "system", "content": "Seja conciso. Use todo o contexto se necessário."},
        {"role": "user", "content": "Resuma este livro de 500 páginas: [texto longo...]"}
    ],
    max_tokens=2000,
    temperature=0.3
)
print(response.choices[0].message.content)
```

```python
# Streaming com contexto longo
stream = client.chat.completions.create(
    model="kimi-k2-0711-preview",
    messages=[{"role": "user", "content": "Analise este código de 10k linhas: [código...]"}],
    stream=True
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

## Upload de Arquivos (Para Contexto Longo)
```python
# Upload arquivo para usar no contexto
file = client.files.create(
    file=open("documento_longo.pdf", "rb"),
    purpose="assistants"
)

# Usar no chat
response = client.chat.completions.create(
    model="kimi-k2-0711-preview",
    messages=[
        {"role": "system", "content": "Analise o documento anexado."},
        {"role": "user", "content": "Quais são os pontos principais?"}
    ],
    file_ids=[file.id]  # Referencia arquivo uploadado
)
print(response.choices[0].message.content)
```

## Function Calling / Tools
```python
tools = [{
    "type": "function",
    "function": {
        "name": "search_web",
        "description": "Search the web",
        "parameters": {
            "type": "object",
            "properties": {"query": {"type": "string"}},
            "required": ["query"]
        }
    }
}]
response = client.chat.completions.create(
    model="kimi-k2-0711-preview",
    messages=[{"role": "user", "content": "Últimas notícias sobre IA no Brasil"}],
    tools=tools,
    tool_choice="auto"
)
```

## Limites Free
- Créditos mensais variam ($10-15 típico)
- **Kimi K2 frequentemente free** (ver dashboard → Models)
- Rate limits: ~30 req/min, ~200K tokens/min
- **Contexto 1M tokens** = ~750k palavras ~ 3 livros
- Após créditos: pay-per-token

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Plataforma original em chinês (console tem versão EN)
- Latência maior para contextos muito longos (>100K tokens)
- Modelos legacy (`moonshot-v1-*`) sendo descontinuados
- Function calling limitado vs OpenAI/Anthropic

## Dicas
- **Kimi K2** = flagship atual, use este (1M contexto)
- Ideal para: **análise de documentos longos, código grande, livros, contratos, logs**
- Use `file_ids` para uploadar PDFs/TXTs grandes (evita estourar tokens no prompt)
- **Temperature baixa (0.1-0.3)** para análise factual
- **Não use** para chat curto/casual (overkill, use Groq/Cerebras)
- **Fallback** para contexto menor: Gemini 2.5 Flash (1M), HF Router

## Comandos Rápidos
```bash
# Listar modelos
curl -H "Authorization: Bearer ***" \
  https://api.moonshot.ai/v1/models

# Chat completion
curl -X POST https://api.moonshot.ai/v1/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{"model": "kimi-k2-0711-preview", "messages": [{"role": "user", "content": "Olá"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/moonshot-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/moonshot-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.