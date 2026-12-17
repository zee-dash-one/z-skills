---
name: roteamento-9router-e-radar
description: Guia de decisão e operação para combos do 9Router (usados por Six, MALICE, OpenCode e API da Anima), integrando rankings do Huggin Radar e ferramentas do z-cockpit (#/9router) para escolher provedores, modelos e ordem de fallback por tipo de tarefa.
---

# Roteamento com 9Router, Huggin Radar e z-cockpit

Base comum de conhecimento para escolher, montar e manter **combos do 9Router** usando os dados reais de modelos, provedores e rankings do **Huggin Radar** expostos pelo **z-cockpit**. Serve tanto para agentes (Six, MALICE, OpenCode, agentes do cockpit) quanto como referência de decisão para a **API da Anima** ao rotear provedores conforme a necessidade da tarefa.

## 1. Papel de cada peça

| Componente | O que faz | Onde consultar |
| --- | --- | --- |
| **9Router** | Endpoint OpenAI-compatível (`http://127.0.0.1:20128/v1`) que executa a cadeia de fallback definida em cada combo (tenta o modelo #1, se falhar por 429/cota/erro cai para o #2, #3...). | Painel 9Router ou `z-cockpit` |
| **Huggin Radar** | Fonte única de verdade de ofertas gratuitas, capacidades (`vision`, `search`, `reasoning`, `contextWindow`, `maxOutput`) e rankings LiveBench por tarefa (`coding` = Programação, `reasoning` = Raciocínio). | `https://huggin-radar.pages.dev/` e `/opt/data/huggin-radar/` |
| **z-cockpit (`#/9router`)** | Governança, filtros, sondas de saúde, sugestões ranqueadas e política conservadora de substituição automática. | `/cockpit/app/#/9router` e `GET /api/9router` |

## 2. Ferramentas do z-cockpit (`#/9router`)

1. **Combos (`#/9router/combos`)**: lista, cria e edita ordem de tentativa, tarefa (`coding` / `reasoning`) e opt-in de substituição automática. Filtrável por tarefa, substituição automática e provedor.
2. **Provedores (`#/9router/provedores`)**: contas cadastradas, status de token e opt-in de sondas (`checks`), permitido **somente** em contas com cobrança bloqueada ou teto de gasto R$ 0.
3. **Modelos (`#/9router/modelos`)**: catálogo completo filtrável por **combo** (em algum combo, fora de combos ou combo específico), **provedor**, **status de teste** (`aprovado`, `sem teste`, `falha/expirado`) e **elegibilidade**, com teste sob demanda (`POST /api/9router/models/test`).
4. **Huggin Radar (`#/9router/radar`)**: sugestões ranqueadas por combo, filtráveis por **tipo de ranking** (`Programação` / `Raciocínio`), combo, tipo (`substituição` / `adição nova`), aplicabilidade, Top N (`Top 5/10/20`) e provedor.
5. **Top 3 por provedor (`#/9router/top3`)**: mostra os **3 melhores modelos de cada provedor por tarefa** em ordem de colocação (`#1`, `#2`, `#3` + posição global no LiveBench), com botão **`Criar combo Top 3`** para gerar combos especializados em 1 clique.

## 3. Matriz de decisão: qual combo usar para quê

| Necessidade / Perfil da chamada | Tipo de ranking (`task`) | Estratégia de combo recomendada | O que priorizar |
| --- | --- | --- | --- |
| **Triagem rápida, chat curto, classificação, resumo simples** | `coding` ou geral | Provedores de menor latência e maior cota gratuita (ex.: Groq, Cerebras, tiers `:free` rápidos) | Latência baixa e estabilidade de cota |
| **Programação, scripts, automação, refatoração (OpenCode, MALICE, agentes)** | `coding` (Programação) | Top modelos de `coding` no `#/9router/top3`, intercalando **pelo menos 2 provedores distintos** no fallback | Pontuação LiveBench `coding` + diversidade de provedor |
| **Arquitetura, planejamento complexo, raciocínio profundo, revisão crítica** | `reasoning` (Raciocínio) | Top modelos de `reasoning` no `#/9router/top3` (ou assinaturas CLI via fallback quando aplicável) | Pontuação LiveBench `reasoning` + `reasoning: true` |
| **Ciclo gerador + revisor (editorial / QA / auditoria)** | `coding` ou `reasoning` | **Dois combos ou modelos de famílias diferentes** entre quem escreve e quem revisa | Evitar que o mesmo modelo aprove o próprio estilo |
| **Multimodal, busca ou contexto grande** | conforme a tarefa | Conferir explicitamente `vision`, `search`, `contextWindow` e `maxOutput` no catálogo antes de incluir no combo | Nunca substituir por modelo com capacidade menor |

## 4. Regras de ouro para montar combos (e rotear na API da Anima)

1. **Fonte única de verdade:** nunca escolher modelo ou ranking de memória. Consultar `#/9router/top3` ou os campos `top_by_provider`, `suggestions` e `models` retornados por `GET /api/9router`.
2. **Diversidade de provedores no fallback:** nunca montar um combo inteiro preso a um único provedor; se a cota/chave daquele provedor cair, o combo para. Combine os `#1` de provedores diferentes (ex.: Provedor A `#1` → Provedor B `#1` → Provedor C `#1` → Provedor A `#2`).
3. **Exigir saúde verificada (`checked: true`):** antes de promover um modelo para rota crítica (Six, MALICE ou API da Anima), testar em `#/9router/modelos` e confirmar status `Aprovado` recente.
4. **Política de substituição automática (`auto: true`):** só ocorre nos combos onde foi ativada explicitamente e somente quando há falha persistente (`≥ 2 dias`), substituto com diferença `≤ 10 pontos` no ranking da mesma tarefa, mesmas capacidades (`vision`, `search`, `reasoning`, `contextWindow`, `maxOutput`) e teste aprovado nas últimas `24h`.
5. **Custo R$ 0:** nunca ativar sondas automáticas em contas com cobrança aberta; nunca gravar chaves ou tokens em prompts, skills ou repositórios.

## 5. Fluxo rápido para criar ou ajustar um combo especializado

1. Defina a **tarefa principal** da rota (`coding` ou `reasoning`) e se há requisito especial (`vision`, `contextWindow`, latência).
2. Abra `#/9router/top3` e filtre pelo **Tipo de ranking** desejado (e `Teste = aprovado`).
3. Compare os `#1` e `#2` de provedores diferentes; se quiser um combo dedicado de um provedor, use **`Criar combo Top 3`**.
4. Para revisar oportunidades em combos já existentes, abra `#/9router/radar` filtrando por **Tipo de ranking** + **Interesse = aplicáveis no combo** + **Posição = Top 10**.
5. Salve a ordem de tentativa e valide na aba **Modelos** filtrando pelo combo criado.
