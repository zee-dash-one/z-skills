---
name: fireworks-ai
description: Use Fireworks AI para modelos open-source (Llama, Qwen, DeepSeek, Mixtral) com free tier.
---
# Fireworks AI — Modelos Open-Source (Free Tier)

## Acesso
- **URL:** https://fireworks.ai
- **Login:** GitHub / Google / Email
- **API Key:** Settings → API Keys
- **Free tier:** $10 créditos/mês (grátis) + modelos free
- **Endpoint:** `https://api.fireworks.ai/inference/v1` (OpenAI-compatible)
- **Python SDK:** `pip install fireworks-ai`

## Modelos Principais (Free / Baixo Custo)
| Modelo | Tipo | Contexto | Custo (1M tokens) |
|--------|------|----------|-------------------|
| `accounts/fireworks/models/llama-v3p1-70b-instruct` | Chat | 128K | Free / ~$0.20 |
| `accounts/fireworks/models/llama-v3p1-8b-instruct` | Chat | 128K | Free / ~$0.06 |
| `accounts/fireworks/models/qwen2p5-72b-instruct` | Chat | 128K | Free / ~$0.20 |
| `accounts/fireworks/models/qwen2p5-32b-instruct` | Chat | 128K | Free / ~$0.10 |
| `accounts/fireworks/models/deepseek-v3` | Chat | 128K | Free / ~$0.14 |
| `accounts/fireworks/models/mixtral-8x7b-instruct` | Chat | 32K | Free / ~$0.24 |
| `accounts/fireworks/models/llama-v3p1-405b-instruct` | Chat | 128K | ~$1.00 |

## Uso (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.fireworks.ai/inference/v1",
    api_key="fw_seu_token"
)

response = client.chat.completions.create(
    model="accounts/fireworks/models/llama-v3p1-70b-instruct",
    messages=[
        {"role": "system", "content": "Seja conciso."},
        {"role": "user", "content": "Explique RAG em 2 frases."}
    ],
    max_tokens=500,
    temperature=0.7
)
print(response.choices[0].message.content)
```

```python
# Streaming
stream = client.chat.completions.create(
    model="accounts/fireworks/models/qwen2p5-72b-instruct",
    messages=[{"role": "user", "content": "Escreva um haiku sobre código"}],
    stream=True
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

## Function Calling / Tools
```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get current weather",
        "parameters": {
            "type": "object",
            "properties": {"city": {"type": "string"}},
            "required": ["city"]
        }
    }
}]
response = client.chat.completions.create(
    model="accounts/fireworks/models/llama-v3p1-70b-instruct",
    messages=[{"role": "user", "content": "Clima em São Paulo"}],
    tools=tools,
    tool_choice="auto"
)
```

## Image Generation (Modelos Suportados)
```python
# Fireworks suporta alguns modelos de imagem via API
response = client.images.generate(
    model="accounts/fireworks/models/flux-1-dev",
    prompt="Cyberpunk city, neon, 8k, photorealistic",
    size="1024x1024",
    n=1
)
print(response.data[0].url)
```

## Limites Free
- $10 créditos/mês (não rolam)
- **Muitos modelos free** (ver dashboard → Models → Free)
- Rate limits: ~100 req/min, ~50K tokens/min
- Após créditos: pay-per-token (competitivo)
- **Não tem**: fine-tuning no free, batch API

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Nomes de modelo usam formato `accounts/fireworks/models/...`
- Latência boa mas > Cerebras/Groq
- Alguns modelos exigem ID exato (sem alias curto)

## Dicas
- **Llama 3.1 70B** = melhor custo/benefício chat free
- **Qwen 2.5 72B** = forte em código/raciocínio
- **DeepSeek-V3** = bom equilíbrio geral
- Use `client.models.list()` para ver modelos free atuais
- **Fallback chain** com Together / Cerebras / HF Router

## Comandos Rápidos
```bash
# Listar modelos
curl -H "Authorization: Bearer ***" \
  https://api.fireworks.ai/inference/v1/models

# Chat completion
curl -X POST https://api.fireworks.ai/inference/v1/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{"model": "accounts/fireworks/models/llama-v3p1-70b-instruct", "messages": [{"role": "user", "content": "Olá"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/fireworks-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/fireworks-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.