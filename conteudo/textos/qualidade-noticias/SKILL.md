---
name: qualidade-noticias
description: >-
  Use quando o usuário pedir para testar, pontuar ou dar nota em notícias antes de
  publicar — "quero 9,8 para cada notícia", "avalie esta edição", "rode o teste das
  notícias". Aplica a rubrica de 10 critérios e exige nota mínima por notícia.
  Também serve para corrigir o texto até passar e para gerar o relatório com a nota
  de cada notícia. Não substitui a revisão humana nem autoriza publicação.
version: 1.0.0
author: Z Server
license: MIT
metadata:
  hermes:
    tags: [Notícia, Qualidade, Teste]
---
# Qualidade de notícias (nota por notícia)

O objetivo é uma nota verificável para **cada** notícia, não uma média que esconde uma notícia fraca. A rubrica é determinística: dez critérios de 0 a 10, média simples, meta configurável (padrão 9,8).

## Como usar

1. **Congele o publicado.** Salve a edição como JSON com `noticias[]` contendo `slug` e os textos atuais. Registre a fonte (URL) e a data da coleta. Nunca meça contra um rascunho sem dizer.
2. **Escreva a proposta** no mesmo formato, com `resumo`, `desmistificacao` e `acoes` revisados. Um slug sem baseline é erro, não nota baixa.
3. **Rode o avaliador** incluído nesta skill: `node scripts/avaliar-noticias.mjs baseline.json proposta.json`. Ele imprime a tabela com a nota de cada notícia e sai com código 1 se alguma ficar abaixo da meta.
4. **Corrija critério por critério.** Nota baixa em fidelidade = número inventado; em fonte/data = resumo sem órgão ou data; em correção/escopo = desmistificação sem erro nomeado ou sem limite; em técnica/oficial = ação sem método ou canal perdido; em coesão = frases longas, aberturas repetidas ou markdown.
5. **Rode de novo** e entregue a tabela final com a menor nota explícita. Depois disso, o texto ainda depende de revisão humana antes de publicar.

## Rubrica

| Critério | O que mede |
|---|---|
| fidelidade | todo número usado existe no texto publicado (`08` = `8`) |
| fonte | o resumo nomeia ao menos uma fonte listada |
| data | o resumo traz mês, dia da semana ou data explícita |
| 4w | resumo com 3+ frases, número e entidade nomeada |
| tom | ausência de urgência artificial, pânico, alarme |
| correção | a desmistificação nomeia o erro e diz por que não procede |
| escopo | marcador de parcial, local, etapa ou depende |
| técnica | 2+ ações concretas com número ou canal verificável |
| oficial | canais do original foram preservados |
| coesão | frases curtas, sem aberturas repetidas, sem markdown/emoji |

## Limites

A rubrica verifica regras formais e travamento de fatos. Ela **não** julga se a interpretação da fonte é correta, se a fonte é confiável ou se o texto é adequado ao momento. Para isso existe a revisão humana. Nunca use a nota como autorização de publicação.

No portal Reserva em Dia, os dados e a proposta avaliada em 24/11/2026 ficam em `produtos/reserva-em-dia/portal/modulos/noticias/app/conteudo/avaliacao-98/`; o mesmo avaliador está versionado em `tools/avaliar-noticias.mjs` naquele módulo.
