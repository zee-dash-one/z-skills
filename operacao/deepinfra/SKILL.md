---
name: deepinfra
description: Use DeepInfra para 100+ modelos open-source (Llama, Qwen, DeepSeek, FLUX, Whisper) com free tier.
---
# DeepInfra — 100+ Modelos Open-Source (Free Tier)

## Acesso
- **URL:** https://deepinfra.com
- **Login:** GitHub / Google / Email
- **API Key:** Settings → API Keys
- **Free tier:** $10-25 créditos/mês + **muitos modelos free**
- **Endpoint:** `https://api.deepinfra.com/v1/openai` (OpenAI-compatible)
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
| `microsoft/Phi-3.5-mini-instruct` | Chat | 128K | Free / ~$0.05 |
| `google/gemma-2-27b-it` | Chat | 8K | Free / ~$0.10 |
| `black-forest-labs/FLUX.1-schnell` | Image | - | Free / ~$0.03/img |
| `black-forest-labs/FLUX.1-dev` | Image | - | ~$0.03/img |
| `openai/whisper-large-v3` | Audio (STT) | - | Free / ~$0.10/hr |

## Uso (OpenAI SDK - Chat)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.deepinfra.com/v1/openai",
    api_key="seu_token_deepinfra"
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

## Audio Transcription (Whisper)
```python
with open("audio.mp3", "rb") as f:
    transcript = client.audio.transcriptions.create(
        model="openai/whisper-large-v3",
        file=f,
        response_format="text"
    )
print(transcript)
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
- Créditos mensais variam ($10-25 típico)
- **Muitos modelos free** (ver dashboard → Models → Free)
- Rate limits: ~100 req/min, ~100K tokens/min
- Após créditos: pay-per-token (muito competitivo)
- **Tem**: chat, image, audio (Whisper), embedding

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Modelos free mudam — verifique dashboard mensalmente
- Nomes de modelo usam formato HuggingFace (`org/Model`)
- Whisper cobra por hora de áudio processado

## Dicas
- **Llama 3.1 70B** = melhor custo/benefício chat free
- **Qwen 2.5 72B** = forte em código/raciocínio
- **Phi-3.5-mini** = muito barato, bom para tarefas simples
- **FLUX Schnell** = imagem rápida e barata
- **Whisper Large v3** = STT multilíngue barato
- Use `client.models.list()` para ver modelos free atuais
- **Fallback chain** ampla (Together, Nebius, Novita, HF Router)

## Comandos Rápidos
```bash
# Listar modelos
curl -H "Authorization: Bearer ***" \
  https://api.deepinfra.com/v1/openai/models

# Chat completion
curl -X POST https://api.deepinfra.com/v1/openai/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{"model": "meta-llama/Meta-Llama-3.1-70B-Instruct", "messages": [{"role": "user", "content": "Olá"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/deepinfra/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/deepinfra/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.