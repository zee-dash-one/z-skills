---
name: reservo-entrega
description: >-
  Consolide a fila e os estudos do Preparo Urbano para o Hil e confira a seleção da edição antes da publicação, quando pedida.
license: MIT
metadata:
  version: "1.0.0"
  author: Z Server
  hermes:
    tags: [Preparo Urbano, Reservo, Edição]
---
# Reservo · entrega da edição

Use o registro curto e os resultados da edição. Abra apenas o item que exigir conferência. Informe ambiente, edição, corte e o que foi sugerido, salvo ou confirmado. Para cada etapa, mostre cobertura, principal conclusão e pendência. Destaque uma melhoria para a próxima coleta. Se o pedido era simular, entregue a prévia sem alterar o painel.

- **Triagem** — altos, aceitáveis, baixos e coincidências por agente.
- **Corte** — entradas e saídas por setor, divergências e concordância nos setores com disputa.
- **Tríplice** — notícias revisadas, três médias, pareceres faltantes e alterações justificadas.
- **Estudos** — identifique comparações incompletas, respostas refeitas e origem das conclusões. Se faltou um teste, retome apenas a etapa correspondente de `reservo-estudos`.

## Se o pedido incluir pré-publicação

Confira no painel de publicação a edição e o corte vinculados. Um corte mais novo pode pertencer à coleta seguinte. Compare as candidatas com as selecionadas, confira repetições, validade dos alertas e notas mínimas. Explique diferenças entre número de grupos, notícias revisadas e selecionadas.

Use [qualidade-noticias](../qualidade-noticias/SKILL.md) para avaliar as notícias da seleção contra a referência correspondente pelos mesmos slugs. Sem referência compatível, identifique a lacuna. A nota de 0 a 10 é uma verificação adicional, separada das três notas editoriais e da comparação de agentes. Uma correção de texto pede nova conferência da versão final.

Entregue o estado para revisão humana. Não publique, sincronize ou reinicie a coleta por concluir o fluxo. Se o Hil já autorizou uma dessas ações, siga o procedimento próprio no ambiente indicado e confirme o resultado antes de anunciar sucesso.
