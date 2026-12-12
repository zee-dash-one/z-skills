---
name: desmistificacao-noticias
description: >-
  Use sempre que for escrever ou revisar o campo "Desmistificação" de uma notícia —
  especialmente no Reserva em Dia, quando a manchete traz um número parcial, uma
  suspeita, um projeto ainda não em vigor ou uma recomendação que virou boato.
  O pedido costuma vir como "desmistifique", "explique o que esse dado não quer dizer"
  ou "tire o alarme dessa notícia". Corrige a interpretação errada com tom calmo,
  sem inventar fato. Não é para artigo de opinião nem resposta a leitor.
version: 1.0.0
author: Z Server
license: MIT
metadata:
  hermes:
    tags: [Notícia, Desmistificação, Editorial]
---
# Desmistificação de notícias

A desmistificação não é um "fact-check" teatral. Ela faz três coisas em 2 a 4 frases: nomeia a leitura errada, explica por que ela não procede e limita o alcance do dado. O leitor deve sair sabendo até onde a informação vale.

## Estrutura

1. **O erro:** "A suspeita de tornado ainda não é confirmação oficial", "Consulta pública não é decreto", "Chuva abaixo da média não é seca em todas as regiões".
2. **A correção:** a razão, com vocabulário do órgão e causalidade — não um "não é X, é Y" decorativo.
3. **O escopo:** parcial, local, por região, etapa de elaboração, tendência, trecho avaliado.

## Passos

1. Leia a fonte e identifique exatamente onde o número ou o termo foi qualificado. A correção precisa apontar o trecho, não contradizer o manchete por impulso.
2. Ajuste a densidade: mais Vetor B (causalidade, termo técnico do órgão), menos Vetor A (drama). A transição entre dado e erro deve ser suave. (skills: dialectical-vector)
3. Pouse a correção no cotidiano do leitor — bairro, rua, nível do rio, validade do remédio, ponto de encontro — sem criar cena nova. A complexidade fica na lógica, não nas palavras. (skills: pait)
4. Se o texto chegar em trechos soltos, reconstrua a continuidade antes de humanizar. (skills: sliding-narrative)
5. Humanize: travam nome, número, data e ressalva; cai o tom de deboche, a tríade e o fecho de camiseta. (skills: humanizacao-textual)

## Critérios de aceite

- Contém uma negação explícita **e** uma correção com razão.
- Contém marcador de escopo: parcial, local, região, etapa, depende, indicador, trechos.
- Nenhum número novo; nenhum adjetivo de alarme; nenhuma autoridade vaga ("especialistas dizem").
- 2 a 4 frases, sem markdown e sem emoji.

## Exemplo

Ruim: "Não é o fim do mundo. Especialistas alertam para o pânico."
Bom: "O termo correto é 'El Niño muito forte', não 'super El Niño'. O aquecimento do Pacífico não garante, sozinho, um tipo de chuva em cada cidade; os efeitos locais dependem de outros sistemas atmosféricos."

## Não faça

- Dizer que algo é boato quando a fonte apenas não confirmou.
- Corrigir com ironia, deboche ou tom de superioridade.
- Introduzir nova causa, novo número ou nova previsão para "reforçar" a correção.
