---
name: novita-ai
description: Use Novita AI para LLM, image e video generation (free tier generoso, 1000+ modelos).
---
# Novita AI — LLM + Image/Video (Free Tier Generoso)

## Acesso
- **URL:** https://novita.ai
- **Login:** GitHub / Google / Email
- **API Key:** Settings → API Keys
- **Free tier:** $10-20 créditos/mês + **modelos free** + free daily runs
- **Endpoint:** `https://api.novita.ai/v3/openai` (OpenAI-compatible)
- **Python SDK:** `pip install openai` (usa OpenAI SDK)

## Modelos Principais (Free / Baixo Custo)
| Modelo | Tipo | Contexto | Custo |
|--------|------|----------|-------|
| `meta-llama/llama-3.1-70b-instruct` | Chat | 128K | Free / ~$0.18 |
| `meta-llama/llama-3.1-8b-instruct` | Chat | 128K | Free / ~$0.06 |
| `qwen/qwen-2.5-72b-instruct` | Chat | 128K | Free / ~$0.20 |
| `deepseek/deepseek-v3` | Chat | 128K | Free / ~$0.14 |
| `mistralai/mixtral-8x7b-instruct` | Chat | 32K | Free / ~$0.24 |
| `black-forest-labs/flux-schnell` | Image | - | Free / ~$0.03/img |
| `black-forest-labs/flux-dev` | Image | - | ~$0.03/img |
| `stability-ai/sdxl` | Image | - | ~$0.04/img |
| `kling-video/v1.5` | Video | - | ~$0.50/video |
| `minimax/video-01` | Video | - | ~$0.40/video |

## Uso (OpenAI SDK - Chat)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.novita.ai/v3/openai",
    api_key="seu_token_novita"
)

response = client.chat.completions.create(
    model="meta-llama/llama-3.1-70b-instruct",
    messages=[
        {"role": "system", "content": "Seja conciso."},
        {"role": "user", "content": "Explique RAG em 2 frases."}
    ],
    max_tokens=500,
    temperature=0.7
)
print(response.choices[0].message.content)
```

## Image Generation
```python
response = client.images.generate(
    model="black-forest-labs/flux-schnell",
    prompt="Cyberpunk city, neon, 8k, photorealistic",
    size="1024x1024",
    n=1,
    response_format="url"
)
print(response.data[0].url)
```

## Video Generation (Async)
```python
# Submit job
job = client.post("/v3/async/video-generation", json={
    "model": "kling-video/v1.5",
    "prompt": "Drone shot of futuristic city at sunset",
    "aspect_ratio": "16:9",
    "duration": 5
}).json()

# Poll for result
import time
while True:
    result = client.get(f"/v3/async/task-result/{job['task_id']}").json()
    if result['status'] == 'succeeded':
        print(result['video_url'])
        break
    time.sleep(5)
```

## Limites Free
- Créditos mensais variam ($10-20 típico)
- **Muitos modelos free** (ver dashboard → Models → Free)
- **Free daily runs** em modelos selecionados
- Rate limits variam por modelo
- Após créditos: pay-per-output

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Video gasta créditos **rápido** ($0.40-0.50/video)
- Free daily runs não garantidos permanentes
- Nomes de modelo usam formato `org/model` (lowercase)
- Queue time para video varia (segundos a minutos)

## Dicas
- **Llama 3.1 70B** = melhor custo/benefício chat free
- **Qwen 2.5 72B** = forte em código/raciocínio
- **FLUX Schnell** = melhor imagem free (4 steps)
- **Kling/Minimax** = melhor video qualidade/preço
- Use `client.models.list()` para ver modelos free atuais
- **Fallback chain** com Together / Nebius / Fal.ai

## Comandos Rápidos
```bash
# Listar modelos
curl -H "Authorization: Bearer ***" \
  https://api.novita.ai/v3/openai/models

# Chat completion
curl -X POST https://api.novita.ai/v3/openai/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{"model": "meta-llama/llama-3.1-70b-instruct", "messages": [{"role": "user", "content": "Olá"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/novita-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/novita-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.