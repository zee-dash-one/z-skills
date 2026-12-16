---
name: together-ai
description: Use Together AI para rodar modelos open-source (Llama, Qwen, DeepSeek) com free tier generoso.
---
# Together AI — Modelos Open-Source (Free Tier Generoso)

## Acesso
- **URL:** https://together.ai
- **Login:** GitHub / Google / Email
- **API Key:** Settings → API Keys (grátis, imediata)
- **Free tier:** $1-5 créditos/mês (varia por promoção) + **modelos free** sem custo
- **Endpoint:** `https://api.together.xyz/v1` (OpenAI-compatible)
- **Python SDK:** `pip install together`

## Modelos Principais (Free / Baixo Custo)
| Modelo | Tipo | Contexto | Custo (1M tokens) |
|--------|------|----------|-------------------|
| `meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo` | Chat | 128K | Free / ~$0.18 |
| `meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo` | Chat | 128K | Free / ~$0.06 |
| `Qwen/Qwen2.5-72B-Instruct-Turbo` | Chat | 128K | Free / ~$0.20 |
| `Qwen/Qwen2.5-32B-Instruct-Turbo` | Chat | 128K | Free / ~$0.10 |
| `deepseek-ai/DeepSeek-V2.5` | Chat | 128K | Free / ~$0.14 |
| `mistralai/Mixtral-8x7B-Instruct-v0.1` | Chat | 32K | Free / ~$0.24 |
| `black-forest-labs/FLUX.1-schnell` | Image | - | Free / ~$0.04/img |
| `black-forest-labs/FLUX.1-dev` | Image | - | ~$0.04/img |

## Uso (OpenAI SDK / Together SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.together.xyz/v1",
    api_key="tgp_seu_token"
)

response = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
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
# Together SDK nativo (streaming melhor)
from together import Together

client = Together(api_key="tgp_seu_token")

stream = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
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
            "properties": {
                "city": {"type": "string"}
            },
            "required": ["city"]
        }
    }
}]
response = client.chat.completions.create(
    model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
    messages=[{"role": "user", "content": "Clima em São Paulo"}],
    tools=tools,
    tool_choice="auto"
)
```

## Limites Free
- Créditos mensais variam ($1-5 típico, promoções sazonais)
- **Modelos "Turbo" muitas vezes free** (ver dashboard → Models → Free)
- Rate limits: ~100 req/min, ~50K tokens/min
- Após créditos: pay-per-token (muito barato vs OpenAI/Anthropic)
- **Não tem**: fine-tuning no free, batch API, provisioned throughput

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Modelos free mudam — verifique dashboard mensalmente
- Latência Turbo > Together Dedicated (paid)
- Alguns modelos exigem `model` exato (sem alias)

## Dicas
- **Llama 3.1 70B Turbo** = melhor custo/benefício chat free
- **Qwen 2.5 72B** = forte em código/raciocínio
- **DeepSeek-V2.5** = bom equilíbrio geral
- **FLUX Schnell** = imagem rápida e barata
- Use `together.Models.list()` para ver modelos free atuais
- **Fallback chain** com HF Router / Groq para robustez

## Comandos Rápidos
```bash
# Listar modelos
curl -H "Authorization: Bearer tgp_seu_token" \
  https://api.together.xyz/v1/models

# Chat completion
curl -X POST https://api.together.xyz/v1/chat/completions \
  -H "Authorization: Bearer tgp_seu_token" \
  -H "Content-Type: application/json" \
  -d '{"model": "meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo", "messages": [{"role": "user", "content": "Olá"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/together-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/together-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.