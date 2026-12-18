---
name: replicate
description: Use Replicate para rodar 1000+ modelos open-source via API (free tier, pay-per-second).
---
# Replicate — 1000+ Modelos via API (Free Tier / Pay-Per-Second)

## Acesso
- **URL:** https://replicate.com
- **Login:** GitHub
- **API Key:** Account → API Tokens
- **Free tier:** $10 créditos/mês (grátis) + modelos community free
- **Endpoint:** REST API + Python/JS SDKs
- **Python SDK:** `pip install replicate`

## Modelos Principais (Exemplos Populares)
| Modelo | Tipo | Uso | Custo |
|--------|------|-----|-------|
| `meta/meta-llama-3.1-70b-instruct` | Chat | Llama 3.1 70B | ~$0.65/1M tok |
| `meta/meta-llama-3.1-8b-instruct` | Chat | Llama 3.1 8B | ~$0.10/1M tok |
| `qwen/qwen-2.5-72b-instruct` | Chat | Qwen 2.5 72B | ~$0.70/1M tok |
| `deepseek-ai/deepseek-v3` | Chat | DeepSeek V3 | ~$0.50/1M tok |
| `black-forest-labs/flux-schnell` | Image | FLUX Schnell | ~$0.003/img |
| `black-forest-labs/flux-dev` | Image | FLUX Dev | ~$0.03/img |
| `stability-ai/sdxl` | Image | SDXL | ~$0.04/img |
| `kling-video/kling-video-v1.5` | Video | Kling 1.5 | ~$0.35/video |
| `minimax/video-01` | Video | Minimax | ~$0.40/video |
| `openai/whisper-large-v3` | Audio | STT | ~$0.10/hr |
| `diran-ai/flux-realism-lora` | Image | FLUX + LoRA realism | ~$0.03/img |

## Uso (Python SDK)
```python
import replicate

client = replicate.Client(api_token="r8_seu_token")

# Chat completion (Llama 3.1 70B)
output = client.run(
    "meta/meta-llama-3.1-70b-instruct",
    input={
        "prompt": "Explique RAG em 2 frases.",
        "system_prompt": "Seja conciso.",
        "max_tokens": 500,
        "temperature": 0.7
    }
)
print("".join(output))
```

```python
# Streaming
for chunk in client.stream(
    "meta/meta-llama-3.1-70b-instruct",
    input={"prompt": "Escreva um haiku sobre código", "max_tokens": 200}
):
    print(chunk, end="")
```

## Image Generation (FLUX)
```python
output = client.run(
    "black-forest-labs/flux-schnell",
    input={
        "prompt": "Cyberpunk city, neon, 8k, photorealistic",
        "aspect_ratio": "16:9",
        "num_inference_steps": 4,
        "seed": 42
    }
)
print(output[0])  # URL da imagem
```

## Video Generation (Async)
```python
# Submit prediction
prediction = client.predictions.create(
    version="kling-video/kling-video-v1.5",
    input={
        "prompt": "Drone shot of futuristic city at sunset",
        "aspect_ratio": "16:9",
        "duration": 5
    }
)

# Poll or webhook
while prediction.status not in ["succeeded", "failed"]:
    prediction = client.predictions.get(prediction.id)
    time.sleep(5)

if prediction.status == "succeeded":
    print(prediction.output)  # URL do vídeo
```

## Audio Transcription (Whisper)
```python
output = client.run(
    "openai/whisper-large-v3",
    input={
        "audio": open("audio.mp3", "rb"),
        "language": "pt",
        "translate": False
    }
)
print(output["text"])
```

## Limites Free
- $10 créditos/mês (não rolam)
- **Modelos community** muitas vezes free/baratos
- Pay-per-second de GPU (cobrança granular)
- Após free: pay-per-use (sem minimum)
- Rate limits por modelo/GPU

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Custo varia por **GPU type** (A100, H100, T4, etc.)
- Cold start pode adicionar 10-30s na primeira request
- Modelos usam formato `owner/model:version` ou `owner/model`
- Queue time varia muito (segundos a minutos)

## Dicas
- **Llama 3.1 70B** = qualidade top, custo médio
- **Llama 3.1 8B** = muito barato, bom para tarefas simples
- **FLUX Schnell** = imagem mais barata (~$0.003)
- **Whisper** = STT barato e confiável
- Use `replicate.models.list()` para explorar
- **Webhooks** para jobs longos (video)
- **Fallback chain** com Fal.ai / Novita / Together

## Comandos Rápidos
```bash
# Listar modelos (precisa token)
curl -H "Authorization: Token ***" \
  https://api.replicate.com/v1/models

# Create prediction
curl -X POST https://api.replicate.com/v1/predictions \
  -H "Authorization: Token ***" \
  -H "Content-Type: application/json" \
  -d '{"version": "meta/meta-llama-3.1-70b-instruct", "input": {"prompt": "Olá"}}'
```

---

Cópia versionada desta skill: [z-skills/operacao/replicate/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/replicate/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.