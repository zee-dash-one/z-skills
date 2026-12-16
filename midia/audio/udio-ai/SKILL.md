---
name: udio-ai
description: Use ao gerar música no Udio (10 créditos/dia + 100/mês free).
---
# Udio — 10 créditos/dia + 100/mês (free)

## Acesso
- **URL:** https://udio.com
- **Login:** Google / Email / Discord
- **Free tier:** 10 créditos/dia + 100/mês (não acumulam)
- **Limite duro:** **Máx 3 músicas completas (2:10)/dia**
- **Modelos:** u-32s (32s), u-130s (2:10)
- **Direitos:** Pessoal; downloads desabilitados no legacy

## Fluxo Básico
1. Login → **Create**
2. **Prompt** (gênero, mood, instrumentos, tema)
3. **Lyrics** (opcional): Custom / Instrumental / Auto
4. **Tags** (ex: "brazilian phonk, 140 bpm, heavy bass, dark")
5. **Create** (2 versões = 2-4 créditos)
6. **Extend / Remix / Inpaint / Edit**

## Estrutura de Prompt
```
[Gênero] + [BPM] + [Mood] + [Instrumentos] + [Estrutura]
Ex: "Brazilian phonk, 145 bpm, aggressive dark, heavy 808 bass, cowbell, syncopated hi-hats, verse-chorus"
```

## Tags Úteis (BR)
| Estilo | Tags |
|--------|------|
| Phonk BR | brazilian phonk, drift phonk, 140-150 bpm |
| Funk MTG | mtg, funk mandelão, 130-140 bpm, tamborzão |
| Trap BR | brazilian trap, 140 bpm, 808, melodic |
| Lo-fi | lo-fi hip hop, chill, jazz samples, 70-90 bpm |

## Extend / Remix / Inpaint
- **Extend:** From timestamp → continuação
- **Remix:** Muda estilo mantendo melodia
- **Inpaint:** Regera trecho específico

## Custo por Ação
| Ação | Créditos |
|------|----------|
| 2x 32s | 2 |
| 2x 130s | 4 |
| Extend | 2 |
| Remix/Inpaint | 2-4 |

## Limites Free
- 10cr/dia + 100/mês (não rolam)
- **Máx 3 músicas 130s/dia** (hard limit)
- 4 simultâneas max
- Sem downloads (legacy)
- Direitos pessoais

## Armadilhas
- Limite 3 músicas/dia é rígido
- Créditos diários + mensais separados
- Extend/Remix gasta rápido

## Dicas de Economia
- **32s first** (2cr) → testar → Extend se gostar
- **Instrumental first** → add lyrics depois
- **Remix** para variar estilo

## Suno vs Udio (Free)
| Aspecto | Suno | Udio |
|---------|------|------|
| Créditos/dia | 50 (~10 songs) | 10 + 100/mês |
| Músicas/dia | ~10 | **3 (hard limit)** |
| Modelo free | v6-mini | u-130s |
| Direitos | Não-comercial | Pessoal |

## Comandos Rápidos (Box)
```python
await goto_url("https://udio.com/create")
await fill_input("[placeholder='Describe the music']", prompt)
# Fill tags → Click Create
```

---

Cópia versionada desta skill: [z-skills/midia/audio/udio-ai/SKILL.md](https://github.com/zee-dash-one/z-skills/blob/main/midia/audio/udio-ai/SKILL.md). Ao mudar esta skill, atualize também o arquivo no repo.