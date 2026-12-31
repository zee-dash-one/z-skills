---
name: reservo-triagem
description: >-
  Classifique notícias do Portal do Preparo Urbano como alto, aceitável ou baixo. Compare com a MALICE e confira se a Triagem pode fechar.
license: MIT
metadata:
  version: "1.0.0"
  author: Z Server
  hermes:
    tags: [Preparo Urbano, Reservo, Notícias, MALICE]
---
# Reservo · Triagem do Portal

Confira ambiente, lote e modo autorizado. Se for simulação, entregue a lista no chat. Preserve os votos existentes. Em **Todas**, separe os cards da coleta e de suas complementações. Confirme a avaliação da MALICE por card antes de compará-la com a sua.

## O que a família pode fazer diferente depois de ler isso?

Pondere **60% negócio** (necessidade reconhecível, vínculo útil com o produto e valor novo para a edição) e **40% preparo** (risco, tempo para agir e medida acessível). Esses pesos orientam o julgamento. Não estime vendas. Dê mais peso à proximidade e ao efeito concreto na rotina, sem privilegiar uma cidade fixa. Uma pauta nacional pode superar um alerta local vencido.

Água, iluminação e custo da despensa podem levar a *A casa entre uma compra e outra*. Rotas de saída em alagamentos podem levar a *Quando a água sobe*. Confira a oferta antes de citar disponibilidade. Evite explorar tragédias para vender.

Confira fonte, local, data, unidade e alcance quando mudarem a decisão. Se só houver manchete, indique a incerteza. Não invente causa, repasse, prazo ou urgência.

Em `/admin/triagem/`, use **Portal**. A **Lista semanal** tem voto independente. Leia primeiro o fato, forme sua avaliação e só então compare com a nota e o motivo da MALICE.

| Nota | Quando usar |
|---|---|
| Alto | Há uma decisão doméstica direta ou um dado útil para uma técnica do produto. Um caso local pode ensinar algo aplicável em outras cidades. |
| Aceitável | O fato ajuda a entender o cenário, mas a ação é indireta, depende de confirmação ou interessa a um público restrito. |
| Baixo | Falta utilidade para o leitor, o alerta venceu sem trazer lição nova ou outra fonte já cobre melhor o mesmo fato. |

- Compare fatos por local, período e efeito. Entre três manchetes sobre o mesmo imposto, prefira a fonte mais sólida com data, alcance e valores verificáveis. Não confunda alertas de mesmo título com ocorrências idênticas. Confira os avisos agrupados antes de votar, pois o voto vale para o grupo.
- Ao divergir, selecione a nota, preencha **Seu motivo** e confirme a nota. Se a nota estiver certa e a explicação contiver erro, mantenha a nota e relate o erro ao Hil. Se o campo estiver bloqueado, não force uma divergência para abri-lo.
- **Baixo** equivale a rejeitar. Quando o Hil reservar o descarte para revisão, deixe esses cards sem voto e liste título, fonte e motivo. Não use ações em lote. No espelho, **Fechar triagem** retira as rejeitadas da fila e guarda os votos no fechamento. Confira os descartes antes de confirmar.
- Confira os setores abaixo da meta indicada no painel, normalmente três aceitas. Em busca complementar, compare as novas com as já aceitas. Repetir uma pauta para preencher a meta reduz o valor da edição.

Ao corrigir, use uma frase direta. Exemplos — “O calor exige planejar água e proteção para a família.” “A projeção ainda não mostra quais alimentos pesaram na compra.”

## Saída

Reconcilie altos, aceitáveis, baixos e pendentes com o total. Diferencie cards agrupados e registros individuais. Informe divergências e motivos. Só use **Fechar** se o pedido cobrir o fechamento e seus descartes e se as pendências estiverem resolvidas. Confira a resposta e o horário antes de repetir qualquer ação. Passe o lote, os totais e a evidência para `reservo-estudos` na etapa Triagem. Se aberto, informe o que impede o fechamento.
