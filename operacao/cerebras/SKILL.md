---
name: cerebras
description: Use Cerebras para inferência ultra-rápida de Llama 3.1 70B/8B (free tier generoso).
---
# Cerebras — Inferência Ultra-Rápida (Free Tier Generoso)

## Acesso
- **URL:** https://cloud.cerebras.ai
- **Login:** GitHub / Email
- **API Key:** Settings → API Keys
- **Free tier:** ~$10-25 créditos/mês (varia por promoção) + modelos free
- **Endpoint:** `https://api.cerebras.ai/v1` (OpenAI-compatible)
- **Python SDK:** `pip install cerebras-cloud-sdk`

## Modelos Principais (Free / Baixo Custo)
| Modelo | Tipo | Contexto | Velocidade | Custo (1M tokens) |
|--------|------|----------|------------|-------------------|
| `llama3.1-70b` | Chat | 128K | ~1800 tok/s | Free / ~$0.10 |
| `llama3.1-8b` | Chat | 128K | ~2500 tok/s | Free / ~$0.02 |

## Uso (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.cerebras.ai/v1",
    api_key="csk_seu_token"
)

response = client.chat.completions.create(
    model="llama3.1-70b",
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
# Cerebras SDK nativo (streaming)
from cerebras.cloud.sdk import Cerebras

client = Cerebras(api_key="csk_seu_token")

stream = client.chat.completions.create(
    model="llama3.1-70b",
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
    model="llama3.1-70b",
    messages=[{"role": "user", "content": "Clima em São Paulo"}],
    tools=tools,
    tool_choice="auto"
)
```

## Limites Free
- Créditos mensais variam (~$10-25 típico, promoções sazonais)
- **Modelos frequentemente free** (ver dashboard → Models → Free)
- Rate limits: ~60 req/min, ~100K tokens/min
- Após créditos: pay-per-token (muito barato)
- **Não tem**: fine-tuning no free, batch API, image generation

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Modelos free mudam — verifique dashboard mensalmente
- Só chat completion (sem image, audio, embedding)
- Latência extremamente baixa (hardware custom Wafer-Scale)

## Dicas
- **llama3.1-70b** = melhor qualidade free
- **llama3.1-8b** = mais rápido, bom para tarefas simples
- Use `client.models.list()` para ver modelos free atuais
- **Fallback chain** com Groq / Together / HF Router para robustez
- Ideal para latência crítica (chat em tempo real, agentes)

## Comandos Rápidos
```bash
# Listar modelos
curl -H "Authorization: Bearer ***" \
  https://api.cerebras.ai/v1/models

# Chat completion
curl -X POST https://api.cerebras.ai/v1/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{"model": "llama3.1-70b", "messages": [{"role": "user", "content": "Olá"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/cerebras/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/cerebras/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.