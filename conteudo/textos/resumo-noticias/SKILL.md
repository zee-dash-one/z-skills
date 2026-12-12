---
name: resumo-noticias
description: >-
  Use sempre que for escrever ou revisar o resumo de uma notícia curta e checada —
  manchete, card de capa ou boletim do Reserva em Dia. O pedido normalmente vem como
  "resuma esta notícia", "melhore o resumo", "prepare a manchete com fonte e data".
  Entrega 3 a 5 frases com fonte e data explícitas, tom calmo e nenhum número inventado.
  Não é para artigo longo, post de rede social nem tradução.
version: 1.0.0
author: Z Server
license: MIT
metadata:
  hermes:
    tags: [Notícia, Resumo, Editorial]
---
# Resumo de notícias

O resumo é a síntese verificável do fato, não uma chamada para clicar. No portal, ele convive com a régua: fonte e data em cada número, sem pânico, sem alarme oficial falso.

## Progressão

Escreva em 3 a 5 frases, nesta ordem: **balanço com data e órgão** → **o que isso significa para quem lê** → **ressalva honesta**. Cada frase prepara a seguinte; o leitor não deve sentir emenda entre trechos.

## Passos

1. **Trave os fatos na fonte primária.** Confira número, data, órgão e URL antes de escrever. Se o texto vier de outra apuração, verifique de novo. (skills: pesquisa-na-web)
2. **Reconstrua a progressão**, em vez de emendar frases soltas: dado → alcance local → ressalva. Use a fusão narrativa para ligar as ideias sem alterar a conclusão. (skills: sliding-narrative)
3. **Escreva no tom do portal.** Números checáveis, verbos no indicativo, nada de "urgente", "pânico", "catástrofe", "última chance". Se o balanço for parcial, diga que é parcial.
4. **Humanize por último.** Travam número, nome, data, link e ressalva; saem o contraste "não é X, é Y", as tríades forçadas e o fecho de camiseta. (skills: humanizacao-textual)
5. Se for preciso gerar rascunho antes da revisão, use o roteamento de escrita; a decisão editorial continua humana. (skills: writer-groq-routing)

## Critérios de aceite

- Fonte nomeada no texto e data explícita (mês, dia da semana ou DD/MM/AAAA).
- Pelo menos 3 frases, com número identificável e entidade nomeada.
- Nenhum número, hora ou órgão que não esteja na fonte.
- Sem linguagem de alarme, sem markdown, sem emoji, sem "especialistas dizem".

## Exemplo

Antes: "As chuvas deixaram muitas pessoas afetadas e o governo pediu calma."
Depois: "O balanço da Defesa Civil do Rio Grande do Sul divulgado em 22 de novembro contabiliza 25.123 pessoas afetadas em 42 cidades. Tupanciretã concentra cinco mortes e 19.780 desalojados. O número ainda pode mudar com os levantamentos."

## Não faça

- Transformar suspeita em confirmação, ou projeção em dado medido.
- Copiar a fonte palavra por palavra; reescreva com as próprias palavras.
- Acrescentar detalhe sensorial, anedota ou opinião que a apuração não traz.
