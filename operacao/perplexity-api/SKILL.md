---
name: perplexity-api
description: Use Perplexity API (Sonar models) para busca + LLM com citações (free tier generoso).
---
# Perplexity API — Sonar Models (Busca + LLM com Citações)

## Acesso
- **URL:** https://www.perplexity.ai/settings/api
- **Login:** Conta Perplexity (GitHub/Google/Email)
- **API Key:** Settings → API → Generate Key
- **Free tier:** $5-10 créditos/mês + **Sonar free** (varia)
- **Endpoint:** `https://api.perplexity.ai` (OpenAI-compatible)
- **Python SDK:** `pip install openai` (usa OpenAI SDK)

## Modelos Principais
| Modelo | Tipo | Contexto | Custo (1M tokens) | Uso |
|--------|------|----------|-------------------|-----|
| `sonar` | Chat + Search | 128K | Free / ~$0.20 | Busca geral + resposta |
| `sonar-pro` | Chat + Search | 200K | ~$1.00 | Busca profunda + resposta |
| `sonar-reasoning` | Reasoning + Search | 128K | ~$0.50 | Raciocínio + busca |
| `sonar-reasoning-pro` | Reasoning + Search | 200K | ~$2.00 | Raciocínio profundo + busca |
| `llama-3.1-sonar-small-128k-online` | Chat + Search | 128K | Free / ~$0.20 | Legacy (Sonar small) |
| `llama-3.1-sonar-large-128k-online` | Chat + Search | 128K | ~$1.00 | Legacy (Sonar large) |

## Uso (OpenAI SDK)
```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.perplexity.ai",
    api_key="pplx_seu_token"
)

# Sonar (busca + resposta com citações)
response = client.chat.completions.create(
    model="sonar",
    messages=[
        {"role": "system", "content": "Seja conciso. Cite fontes."},
        {"role": "user", "content": "Qual a previsão do tempo para São Paulo amanhã?"}
    ],
    max_tokens=500,
    temperature=0.2
)
print(response.choices[0].message.content)
# Citações em: response.choices[0].message.citations (se disponível)
```

```python
# Sonar Pro (busca mais profunda)
response = client.chat.completions.create(
    model="sonar-pro",
    messages=[
        {"role": "system", "content": "Responda com detalhes e cite fontes."},
        {"role": "user", "content": "Compare as economias do Brasil e Argentina em 2024"}
    ],
    max_tokens=1000,
    temperature=0.3
)
print(response.choices[0].message.content)
```

```python
# Sonar Reasoning (cadeia de pensamento + busca)
response = client.chat.completions.create(
    model="sonar-reasoning",
    messages=[
        {"role": "system", "content": "Raciocine passo a passo. Cite fontes."},
        {"role": "user", "content": "Por que o PIB do Brasil cresceu 2.9% em 2023?"}
    ],
    max_tokens=1500,
    temperature=0.1
)
print(response.choices[0].message.content)
```

## Streaming
```python
stream = client.chat.completions.create(
    model="sonar",
    messages=[{"role": "user", "content": "Últimas notícias sobre IA no Brasil"}],
    stream=True
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

## Parâmetros Úteis
```python
response = client.chat.completions.create(
    model="sonar",
    messages=[{"role": "user", "content": "Notícias IA Brasil"}],
    search_domain_filter=["g1.globo.com", "folha.uol.com.br"],  # Filtrar domínios
    search_recency_filter="week",  # "day", "week", "month", "year"
    return_citations=True,
    return_images=False,
    return_related_questions=False
)
```

## Limites Free
- Créditos mensais variam ($5-10 típico)
- **Sonar (base) frequentemente free** (ver dashboard)
- Rate limits: ~20 req/min, ~50K tokens/min
- Após créditos: pay-per-token
- **Único**: busca web integrada + citações automáticas

## Armadilhas
- Créditos **não rolam** (use ou perca mensalmente)
- Modelos "online" = buscam web; "offline" = só knowledge cutoff
- `sonar-pro` e `reasoning-pro` custam **5-10x mais**
- Citações vêm no campo `citations` (array de URLs)
- Latência > LLMs puros (faz busca antes de responder)

## Dicas
- **Sonar (base)** = melhor custo/benefício free para busca+resposta
- Use `search_recency_filter` para notícias recentes
- Use `search_domain_filter` para fontes confiáveis
- **Temperature baixa (0.1-0.3)** para factualidade
- **Não use** para chat casual (use Groq/Together/Cerebras)
- Ideal para: fact-checking, notícias, pesquisa técnica, comparações

## Comandos Rápidos
```bash
# Chat completion com busca
curl -X POST https://api.perplexity.ai/chat/completions \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{"model": "sonar", "messages": [{"role": "user", "content": "Clima SP amanhã"}]}'
```

---

Cópia versionada desta skill: [z-skills/operacao/perplexity-api/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/operacao/perplexity-api/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.