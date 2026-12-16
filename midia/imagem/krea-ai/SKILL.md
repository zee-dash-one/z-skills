---
name: krea-ai
description: Use ao gerar imagens no Krea.ai (100 units/dia free, realtime canvas).
---
# Krea.ai — 100 compute units/dia (free)

## Acesso
- **URL:** https://krea.ai
- **Login:** Google / Email
- **Free tier:** 100 compute units/dia (reset diário)
- **Modelos:** 60+ (Krea 2/3, Nano Banana, Flux, Seedance, Kling, Wan, LTX)
- **Imagem:** ~50 Krea 2 Turbo/dia ou ~2 Nano Banana 1K/dia
- **Vídeo:** Zero slots no free (só paid)
- **LoRA:** Treino limitado (50 imgs)
- **Upscale:** Até 2K

## Fluxo Básico — Generate (Imagem)
1. Login → **Generate**
2. **Prompt** + **Negative Prompt**
3. **Model:** Krea 3 (default), Krea 2, Nano Banana, Flux, etc.
4. **Settings:** Aspect Ratio, Steps, Guidance, Sampler
5. **Generate**

## Realtime Canvas (Sketch → Image Live)
1. Tools → **Realtime Canvas**
2. Desenhe esboço (pincel, formas, texto)
3. **Prompt** descritivo
4. **Strength:** 0.3-0.7 (baixo = segue esboço, alto = cria livre)
5. **Realtime:** ON = atualiza conforme desenha
6. Tokens: ~2-5 por update

## Enhance / Upscale
1. Tools → **Enhance**
2. Upload imagem → **2K Upscale** (free)
3. **Face Enhance** (opcional)
4. Tokens: ~5-10

## Video (Paid Only no Free)
- Free tier: **Video concurrency 0**
- Modelos paid: Seedance, Kling, MiniMax, LTX, Wan, Veo 3, Sora 2
- Custo: ~250-500 units/video curto

## LoRA Training (Limited Free)
1. Tools → **Train LoRA**
2. Upload 10-50 imagens (máx 50 no free)
3. Trigger word + config → **Train**
4. Disponível em Generate como modelo

## Dicas de Economia
- **Krea 2 Turbo** = melhor custo/benefício (~2 units/gen)
- **Realtime Canvas** para iteração rápida (gasta pouco)
- **Nano Banana** só para final (45 units)
- **Enhance** só no asset final
- Units **não acumulam** — use diariamente

## Armadilhas
- **Zero vídeo no free** (interface mostra mas bloqueia)
- 1 imagem por vez (concurrency 1)
- Gerações públicas
- Sem API no free

## Exemplo Prompt (Krea 3)
```
[Assunto] + [Estilo] + [Iluminação] + [Câmera] + [Detalhes técnicos]
Ex: "Futuristic cityscape at night, neon reflections on wet streets, cyberpunk aesthetic, volumetric fog, cinematic lighting, 35mm lens, 8k, unreal engine 5 render"
```

## Comandos Rápidos (Box)
```python
await goto_url("https://krea.ai/generate")
await fill_input("[placeholder='Describe your image']", prompt)
# Select model dropdown
# Click Generate

# Realtime Canvas
await goto_url("https://krea.ai/realtime")
# Draw + prompt + strength slider
```

---

Cópia versionada desta skill: [z-skills/midia/imagem/krea-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/midia/imagem/krea-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.