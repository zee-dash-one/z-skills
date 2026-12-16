---
name: google-ai-studio
description: Use para API Gemini grátis no Google AI Studio (15 req/min, 1.5M tokens/min).
---
# Google AI Studio — API Gemini Gratuita Generosa

## Acesso
- **URL:** https://aistudio.google.com
- **Login:** Conta Google
- **API Key:** Grátis, imediata (Settings → Get API Key)
- **Free tier:** 15 req/min, 1M tokens/min, 1.500 req/dia
- **Modelos:** Gemini 2.5 Flash, 2.0 Flash, 1.5 Pro/Flash, Imagen 3, Veo

## Modelos Principais
| Modelo | Uso | Context Window |
|--------|-----|----------------|
| Gemini 2.5 Flash | Raciocínio, coding, agente | 1M tokens |
| Gemini 2.0 Flash | Rápido, multimodal | 1M tokens |
| Gemini 1.5 Pro | Complexo, longo contexto | 2M tokens |
| Gemini 1.5 Flash | Rápido, barato | 1M tokens |
| Imagen 3 | Geração imagem | - |
| Veo | Geração vídeo | - |

## API (Python)
```python
import google.generativeai as genai

API_KEY = "sua_api_key"  # aistudio.google.com → Get API Key
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel('gemini-2.5-flash')
response = model.generate_content([
    "Sistema: Seja conciso.",
    "Usuário: Explique quantum computing em 3 frases."
])
print(response.text)

# Streaming
for chunk in model.generate_content_stream(prompt):
    print(chunk.text, end="")
```

## API (REST / OpenAI-compatible)
```bash
curl -X POST https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=$API_KEY \
  -H 'Content-Type: application/json' \
  -d '{"contents": [{"parts": [{"text": "Seu prompt"}]}]}'
```

## Multimodal (Imagem + Texto)
```python
import PIL.Image

img = PIL.Image.open("image.jpg")
response = model.generate_content(["Descreva esta imagem:", img])
```

## Function Calling / Tools
```python
tools = [
    {"name": "get_weather", "description": "Get weather", "parameters": {...}}
]
model = genai.GenerativeModel('gemini-2.5-flash', tools=tools)
```

## Limites Free
- 15 requests/minute
- 1.000.000 tokens/minute
- 1.500 requests/day
- Rate limit: 429 se exceder
- **Não tem**: fine-tuning, batch API, provisioned throughput

## Dicas
- **Gemini 2.5 Flash** = melhor custo/benefício free
- Use **system_instruction** para comportamento consistente
- **Streaming** para UX melhor
- **Safety settings** ajustáveis (BLOCK_NONE a BLOCK_HIGH)
- Cache de contexto (paid only)

## Armadilhas
- Limite diário 1.500 req (não tokens)
- 429 = backoff exponencial
- Dados podem ser usados para treino (opt-out no painel)
- Veo/Imagen 3 têm quotas separadas

## Comandos Rápidos (Box)
```python
await goto_url("https://aistudio.google.com")
# Get API Key → Copy
# Use em código local
```

---

Cópia versionada desta skill: [z-skills/operacao/google-ai-studio/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/google-ai-studio/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.