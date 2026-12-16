---
name: huggingface-router
description: Use HF Inference Providers router (OpenAI-compatível, fallback chain).
---
# Hugging Face Inference Providers Router

## Acesso
- **URL:** https://huggingface.co/inference-providers
- **Login:** Conta HF
- **Token:** Settings → Access Tokens → New token (read)
- **Endpoint:** `https://router.huggingface.co/v1` (OpenAI-compatible)
- **Free tier:** ~$0.10/mês créditos (router para Groq, Together, Fireworks, Cerebras, etc.)

## Modelos Disponíveis (Exemplos)
| Provedor | Modelos |
|----------|---------|
| Groq | Llama 3.1 70B/8B, Mixtral, Gemma 2 |
| Together | Llama 3.1, Qwen 2.5, DeepSeek, FLUX |
| Fireworks | Llama 3.1, Mixtral, Qwen |
| Cerebras | Llama 3.1 70B (ultra-rápido) |
| SambaNova | Llama 3.1, Nemotron |
| Nebius | Qwen, DeepSeek, FLUX |
| Novita | SDXL, FLUX, LLMs |
| Featherless | Modelos quantizados |

## Uso (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key="hf_seu_token"
)

response = client.chat.completions.create(
    model="meta-llama/Llama-3.1-70B-Instruct",
    messages=[
        {"role": "system", "content": "Seja conciso."},
        {"role": "user", "content": "Explique RAG em 2 frases."}
    ],
    max_tokens=500,
    temperature=0.7
)
print(response.choices[0].message.content)
```

## Fallback Chain (Recomendado)
```python
MODELS_FALLBACK = [
    "cerebras/llama-3.1-70b",
    "groq/llama-3.1-70b",
    "together/llama-3.1-70b",
    "fireworks/llama-3.1-70b",
    "nebius/llama-3.1-70b",
]

def chat_with_fallback(messages):
    for model in MODELS_FALLBACK:
        try:
            return client.chat.completions.create(model=model, messages=messages)
        except Exception as e:
            print(f"{model} falhou: {e}")
            continue
    raise Exception("Todos provedores falharam")
```

## Image Generation (via Router)
```python
response = client.images.generate(
    model="black-forest-labs/FLUX.1-schnell",
    prompt="Cyberpunk city, neon, 8k",
    size="1024x1024",
    n=1
)
```

## Limites Free
- ~$0.10/mês ≈ poucas centenas de requests
- Muitos modelos retornam 404/410 (hosts rotacionam)
- **Use fallback chain** — espere misses
- Rate limits variam por provedor

## Armadilhas
- Créditos **muito baixos** (~$0.10/mês)
- Não é tier principal — use como fallback
- Modelos somem/voltam sem aviso
- Latência varia (Cerebras < Groq < Together)
- Alguns modelos exigem `provider/model` syntax

## Dicas
- **Cerebras** = menor latência (hardware custom)
- **Groq** = bom equilíbrio velocidade/confiabilidade
- **Together** = mais modelos estáveis
- Teste `client.models.list()` para ver disponíveis
- Use `provider/model` (ex: `groq/llama-3.1-70b`) para fixar provedor

## Comandos Rápidos
```bash
# Listar modelos disponíveis
curl -H "Authorization: Bearer $HF_TOKEN" \
  https://router.huggingface.co/v1/models
```

---

Cópia versionada desta skill: [z-skills/operacao/huggingface-router/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/huggingface-router/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.