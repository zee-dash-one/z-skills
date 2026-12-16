---
name: fal-ai
description: Use Fal.ai para image/video API (free daily runs, 1000+ modelos).
---
# Fal.ai — 1000+ Modelos Image/Video (Free Daily Runs)

## Acesso
- **URL:** https://fal.ai
- **Login:** GitHub / Email
- **API Key:** Settings → API Keys
- **Free tier:** Signup credits (~$10 promos) + **free daily runs** em modelos selecionados
- **Endpoint:** REST API + Python/JS SDKs

## Modelos Principais (Free Daily Runs)
| Modelo | Tipo | Uso |
|--------|------|-----|
| `fal-ai/minimax-video/h3-max` | Video | Text-to-Video, Image-to-Video |
| `fal-ai/ltx-video` | Video | LTX 19B 5s 512p |
| `fal-ai/flux/schnell` | Image | FLUX.1 Schnell (rápido) |
| `fal-ai/flux/dev` | Image | FLUX.1 Dev (qualidade) |
| `fal-ai/stable-diffusion-xl` | Image | SDXL base/refiner |
| `fal-ai/kling-video` | Video | Kling 1.5/2.0 |
| `fal-ai/wan-video` | Video | Wan 2.1 |
| `fal-ai/seedance` | Video | Seedance 2.5 |
| `fal-ai/whisper` | Audio | STT multilíngue |

## Python SDK
```python
import fal_client

fal_client.api_key = "sua_fal_key"

# Image generation
result = fal_client.subscribe(
    "fal-ai/flux/schnell",
    arguments={
        "prompt": "Cyberpunk city, neon, 8k, photorealistic",
        "image_size": "landscape_16_9",
        "num_inference_steps": 4,
        "seed": 42
    }
)
print(result["images"][0]["url"])

# Video generation (Minimax H3 Max)
result = fal_client.subscribe(
    "fal-ai/minimax-video/h3-max",
    arguments={
        "prompt": "Drone shot of futuristic city at sunset",
        "aspect_ratio": "16:9",
        "duration": 5
    }
)
print(result["video"]["url"])
```

## REST API (curl)
```bash
curl -X POST https://fal.run/fal-ai/flux/schnell \
  -H "Authorization: Key $FAL_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Cyberpunk city", "image_size": "landscape_16_9"}'
```

## Webhooks (Async)
```python
# Submit job
job = fal_client.queue.submit("fal-ai/kling-video", arguments={...})
# Poll or webhook
result = fal_client.queue.get(job.request_id)
```

## Free Daily Runs (Modelos Selecionados)
- **MiniMax H3 Max**: Free daily generations
- **LTX Video**: Free runs
- **FLUX Schnell**: Free runs
- Verifique em fal.ai/models → badge "Free"

## Limites Free
- Signup credits ~$10 (promocional, gasta rápido em video)
- Free daily runs: limitados, não publicado exato
- Após free: pay-per-output (~$0.02+/imagem, ~$0.50+/video)
- Rate limits por modelo

## Armadilhas
- Video gasta créditos **muito rápido** ($0.50-2.00/video)
- Free daily runs não garantidos permanentes
- Queue time varia (segundos a minutos)
- Alguns modelos exigem GPU específica (queue maior)

## Dicas
- **FLUX Schnell** = melhor custo/benefício imagem (4 steps)
- **MiniMax H3** = melhor video free daily
- **LTX Video** = rápido, 512p, bom para teste
- Use `fal_client.subscribe()` para sync, `queue.submit()` para async
- Webhooks para jobs longos (video)

## Comandos Rápidos (Box)
```python
await goto_url("https://fal.ai/models")
# Browse models → Copy endpoint → Use in code
```

---

Cópia versionada desta skill: [z-skills/operacao/fal-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/fal-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.