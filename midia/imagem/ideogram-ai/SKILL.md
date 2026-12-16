---
name: ideogram-ai
description: Use ao gerar imagens com texto no Ideogram (créditos semanais free).
---
# Ideogram — Texto em Imagem (10-30 créditos/semana free)

## Acesso
- **URL:** https://ideogram.ai
- **Login:** **Obrigatório Google ou Apple** (Microsoft/email = zero créditos free)
- **Free tier:** 10-30 créditos **semanais** (reset sábado 00:00 UTC)
- **Modelo 4.0:** Turbo=1cr, Balanced=2cr, Quality=3cr (4 imgs/gen)
- **Direitos:** Comercial permitido; gerações **públicas**

## Fluxo Básico
1. Login Google/Apple → **Generate**
2. **Prompt** com texto entre aspas: `"TEXTO EXATO" no estilo neon`
3. **Model:** 4.0 (Turbo/Balanced/Quality)
4. **Aspect Ratio:** 1:1, 16:9, 9:16, 3:2, 2:3, 4:5, 5:4
5. **Magic Prompt:** ON (expande prompt automaticamente)
6. **Generate** (1 por vez, fila única)

## Prompt com Texto (Estrutura)
```
[Descrição da cena] + "TEXTO EXATO ENTRE ASPAS" + [Estilo do texto] + [Contexto]
Ex: "Modern logo for coffee shop, minimalist, "BEAN & BREW" in bold sans-serif, white on dark background, professional branding"
```

## Dicas para Texto Perfeito
- **Aspas obrigatórias** no texto desejado
- **Palavras-chave de estilo:** "bold", "sans-serif", "serif", "handwritten", "neon", "3d", "metallic", "glossy", "embroidered"
- **Posição:** "centered", "top", "bottom", "curved", "arched"
- **Efeito:** "glow", "shadow", "outline", "gradient", "texture"
- **Magic Prompt ON** melhora muito

## Custo por Geração (4 imagens)
| Qualidade | Créditos | Imagens por semana (30cr) |
|-----------|----------|---------------------------|
| Turbo | 1 | 120 |
| Balanced | 2 | 60 |
| Quality | 3 | 40 |

## Limites Free
- 10-30 créditos/semana (não acumulam)
- **1 geração por vez** (sem batch)
- Gerações **públicas** na galeria
- Download: JPEG original size
- Allowance só cai desde 2024 (era diário, virou semanal)

## Armadilhas
- **Só Google/Apple** tem free credits
- Microsoft/email = **zero** free
- Sem geração privada no free
- Fila única = lento se muitos na fila
- Qualidade Turbo = artefatos em texto complexo

## Dicas de Economia
- Use **Turbo** para testar conceito (1cr)
- **Quality** só para final (3cr)
- Texto curto = melhor resultado
- Evite textos longos (>15 chars) no Turbo

## Exemplo: Logo com Texto
```
Prompt: "Clean modern logo for tech startup, "NEXUS AI" in geometric sans-serif, electric blue gradient, white background, minimal, vector style"
Model: 4.0 Quality (3cr)
Aspect: 1:1
Magic Prompt: ON
```

## Comandos Rápidos (Box)
```python
await goto_url("https://ideogram.ai/generate")
await fill_input("[placeholder='Describe your image']", prompt)
# Select model Quality
# Click Generate
```

---

Cópia versionada desta skill: [z-skills/midia/imagem/ideogram-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/midia/imagem/ideogram-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.