---
name: suno-ai
description: Use ao gerar música no Suno (50 créditos/dia free, ~10 músicas).
---
# Suno — 50 créditos/dia (free)

## Acesso
- **URL:** https://suno.com
- **Login:** Google / Apple / Email / Discord
- **Free tier:** 50 créditos/dia (reset diário), modelo v6-mini apenas, ~10 músicas/dia
- **Direitos:** Suno detém direitos; uso **pessoal não-comercial**; sem download mensal

## Fluxo Básico (Web)
1. Login → **Create**
2. **Prompt** (descrição da música: gênero, mood, instrumentos, tema)
3. **Lyrics** (opcional): Custom / Instrumental / Auto-generate
4. **Style Tags** (ex: "brazilian phonk, heavy bass, 140 bpm, dark atmosphere")
5. **Generate** (2 versões por geração = ~5 créditos cada)
6. **Extend / Remix / Cover** para expandir

## Estrutura de Prompt Eficaz
```
[Gênero principal] + [Sub-gênero] + [BPM] + [Mood] + [Instrumentos-chave] + [Estrutura]
Ex: "Brazilian phonk, drift phonk, 140 bpm, aggressive dark, heavy 808 bass, cowbell, syncopated hi-hats, verse-chorus-verse"
```

## Tags de Estilo Úteis (BR)
| Estilo | Tags |
|--------|------|
| Phonk BR | brazilian phonk, drift phonk, slovenian phonk, 140-150 bpm |
| Funk MTG | mtg, funk mandelão, 130-140 bpm, tamborzão |
| Trap BR | brazilian trap, 140 bpm, 808, melodic |
| Lo-fi | lo-fi hip hop, chill, jazz samples, 70-90 bpm |
| Sertanejo | sertanejo universitário, violão, acordeão |
| Pagode | pagode romântico, cavaquinho, tantã |

## Extend (Estender Música)
1. Na música gerada → **Extend**
2. **From timestamp** (ex: 1:30) → **Add lyrics** ou **Instrumental**
3. Gera continuação (gasta créditos)

## Remix
- **Remix** → muda estilo mantendo melodia/letras
- Útil: versão acústica, remix eletrônico, change genre

## Cover
- **Cover** → mesma melodia, novo estilo/vocal
- Gasta créditos

## Limites Free
- 50 créditos/dia (não acumulam)
- Modelo v6-mini apenas (v6, v6.1, wild só paid)
- Fila: 4 gerações simultâneas max
- Sem stem separation
- Sem download mensal (só streaming)
- Gerações públicas

## Dicas de Economia
- **1 geração por vez** → avalie antes de gastar mais
- Use **Style Tags** precisos → menos retries
- **Instrumental first** → depois add lyrics se gostar
- **Extend** gasta menos que nova geração completa

## Armadilhas
- Direitos: **não pode monetizar** no free
- Créditos **não rolam** (use ou perca)
- v6-mini = qualidade inferior a v6 paid
- Fila lenta horário pico

## Exemplo Completo (Phonk BR)
```
Prompt: "High energy Brazilian phonk track for gym workout, aggressive dark atmosphere, heavy distorted 808 bass, fast cowbell patterns, syncopated trap hi-hats, 145 bpm, verse-chorus structure, male vocal chops"
Style: brazilian phonk, drift phonk, 145 bpm, dark, heavy bass, cowbell, energetic
Lyrics: [Instrumental] ou custom Portuguese lyrics
```

## Comandos Rápidos (Box)
```python
await goto_url("https://suno.com/create")
await fill_input("[placeholder='Describe the music you want']", prompt)
# Click Style Tags input → fill
# Click Generate
```

---

Cópia versionada desta skill: [z-skills/midia/audio/suno-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/midia/audio/suno-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.