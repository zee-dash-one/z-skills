---
name: nebius-ai
description: Use Nebius AI Studio para modelos open-source (Llama, Qwen, DeepSeek, FLUX) com free tier.
---
# Nebius AI Studio — Modelos Open-Source (Free Tier)

## Acesso
- **URL:** https://studio.nebius.ai
- **Login:** GitHub / Google / Email
- **API Key:** Settings → API Keys
- **Free tier:** $10-20 créditos/mês + modelos free
- **Endpoint:** `https://api.studio.nebius.ai/v1` (OpenAI-compatible)
- **Python SDK:** `pip install openai` (usa OpenAI SDK)

## Modelos Principais (Free / Baixo Custo)
| Modelo | Tipo | Contexto | Custo (1M tokens) |
|--------|------|----------|-------------------|
| `meta-llama/Meta-Llama-3.1-70B-Instruct` | Chat | 128K | Free / ~$0.18 |
| `meta-llama/Meta-Llama-3.1-8B-Instruct` | Chat | 128K | Free / ~$0.06 |
| `Qwen/Qwen2.5-72B-Instruct` | Chat | 128K | Free / ~$0.20 |
| `Qwen/Qwen2.5-32B-Instruct` | Chat | 128K | Free / ~$0.10 |
| `deepseek-ai/DeepSeek-V3` | Chat | 128K | Free / ~$0.14 |
| `mistralai/Mixtral-8x7B-Instruct-v0.1` | Chat | 32K | Free / ~$0.24 |
| `black-forest-labs/FLUX.1-schnell` | Image | - | Free / ~$0.04/img |
| `black-forest-labs/FLUX.1-dev` | Image | - | ~$0.04/img |

## Uso (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.studio.nebius.ai/v1",
    api_key="nb_seu_token"
)

response = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3.1-70B-Instruct",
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
    model="Qwen/Qwen2.5-72B-Instruct",
    messages=[{"role": "user", "content": "Escreva um haiku sobre código"}],
    stream=True
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
```

## Image Generation (FLUX)
```python
response = client.images.generate(
    model="black-forest-labs/FLUX.1-schnell",
    prompt="Cyberpunk city, neon, 8k, photorealistic",
    size="1024x1024",
    n=1,
    response_format="url"
)
print(response.data[0].url)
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
    model="meta-llama/Meta-Llama-3.1-70B-Instruct",
    messages=[{"role": "user", "content": "Clima em São Paulo"}],
    tools=tools,
    tool_choice="auto"
)
```

## Limites Free
- Créditos mensais variam ($10-20 típico)
- **Modelos frequentemente free** (ver dashboard → Models → Free)
- Rate limits: ~100 req/min, ~50K tokens/min
- Após créditos: pay-per-token (competitivo vs Together)
- **Tem**: image generation (FLUX) no free tier

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Modelos free mudam — verifique dashboard mensalmente
- Nomes de modelo usam formato HuggingFace (`org/model`)
- Latência similar a Together AI

## Dicas
- **Llama 3.1 70B** = melhor custo/benefício chat free
- **Qwen 2.5 72B** = forte em código/raciocínio
- **DeepSeek-V3** = bom equilíbrio geral
- **FLUX Schnell** = imagem rápida e barata (tem no free)
- Use `client.models.list()` para ver modelos free atuais
- **Fallback chain** com Together / Fireworks / HF Router

## Comandos Rápidos
```bash
# Listar modelos
curl -H "Authorization: Bearer ***" \
  https://api.studio.nebius.ai/v1/models

# Chat completion
curl -X POST https://api.studio.nebius.ai/v1/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{"model": "meta-llama/Meta-Llama-3.1-70B-Instruct", "messages": [{"role": "user", "content": "Olá"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/nebius-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/nebius-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.