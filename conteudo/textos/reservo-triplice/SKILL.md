---
name: reservo-triplice
description: >-
  Revise a Triagem tríplice do Preparo Urbano. Dê três notas de 1 a 5 e três pareceres sobre a MALICE, com justificativa para cada texto alterado.
license: MIT
metadata:
  version: "1.0.0"
  author: Z Server
  hermes:
    tags: [Preparo Urbano, Reservo, Notícias, MALICE]
---
# Triagem tríplice do Preparo Urbano

Ajude o leitor a interpretar a notícia e decidir o que fazer, mesmo que a situação anunciada não se concretize. A tarefa é editorial. Deixe a apuração da veracidade para uma etapa própria. Preserve atribuições, hipóteses, datas e incertezas. Confira a segurança de qualquer instrução que acrescentar, sobretudo em emergências.

Antes de começar, reconcilie as pautas aceitas no corte com os registros de texto. Um grupo pode gerar mais de uma notícia. Separe textos em geração, propostas incompletas, rascunhos e confirmações. Se faltarem propostas, informe os IDs e campos. Em consulta, pare no diagnóstico. Não atribua à MALICE uma resposta que ela não deu.

## Leia como o leitor

Leia a manchete e os três textos juntos. Identifique qual conclusão apressada a manchete favorece, qual detalhe muda essa leitura e qual ação continua útil diante da dúvida. Forme seu julgamento antes de comparar com as três propostas da MALICE. Confira se ela repetiu o mesmo motivo nos três campos ou deu nota máxima só porque o formato passou.

| Campo | O que merece nota alta | O que revisar |
|---|---|---|
| Resumo | A primeira frase dá vontade de continuar porque mostra uma consequência concreta. O leitor entende o que ocorreu, onde, quando e com quem. | Corte burocracia, repetição da manchete, listas sem função, comentários sobre a geração e trechos de outra pauta. Preserve a fonte. Se há só uma chamada, escreva pouco. |
| Desmistificação | Coloca o risco na escala certa. Explica qual salto de raciocínio a manchete convida a fazer e qual dado ou condição muda essa conclusão. | Evite inventar um medo absurdo para negá-lo, mandar manter a calma ou relativizar violência e perigo. Preserve a necessidade de agir quando o risco é real. |
| Na Prática | Uma técnica da casa, de preparo urbano, digital ou geral, ou uma estratégia comportamental liga a preocupação a uma ação viável. | Substitua conselhos vagos por um gesto, uma ocasião e uma forma de conferir o resultado. Evite forçar produto, telefone ou técnica sem utilidade para o leitor. |

Quando couber, use um plano do tipo “se acontecer X, farei Y”, um lembrete no lugar da decisão, uma pausa antes de pagar ou uma alternativa já combinada. Uma técnica simples que cabe na rotina vale mais que uma lista de providências.

## Nota e parecer por campo

Use a mesma escala para os três campos. Julgue cada parte pelo que ela precisa entregar. Um resumo curto pode funcionar bem, e o mesmo fato pode render uma prática fraca. Não transplante automaticamente a nota da MALICE de um campo para os demais.

| Nota | Referência editorial |
|---|---|
| 5 | Cumpre a função com clareza, precisão e utilidade específica. |
| 4 | Funciona bem, com uma limitação pequena que não impede o uso. |
| 3 | Entrega o essencial, com pouco contexto, pouca força ou pouca aplicação. |
| 2 | A lacuna muda a interpretação ou impede o leitor de agir. Exige revisão substancial. |
| 1 | Inutilizável, desconectado da notícia, enganoso ou perigoso. |

Se faltar um detalhe, pergunte se ele mudaria a decisão do leitor. A ausência de contexto secundário cabe em 4. Se a omissão puder levar à ação errada, use 2 ou 1 conforme o risco. Se o trecho disponível for curto, preserve o limite sem completar lacunas por conta própria.

Escreva três pareceres curtos e independentes, inclusive se concordar. Diga o que funciona ou falhou no campo e como isso se relaciona com a análise da MALICE. Se o texto mudar, registre também o motivo da edição. O parecer orienta a avaliação. A justificativa ensina a melhorar a próxima redação. Mantenha ambos fora do texto público.

Para cada campo, separe **nota**, **parecer** e, quando houver alteração, **novo texto** e **justificativa**. Por exemplo, o parecer “A MALICE deu 5 pela presença de uma fonte, mas a prática só pede atenção” avalia a sugestão. A justificativa “Incluí a conferência do extrato antes de repetir a transferência” explica a mudança.

## Exemplo de raciocínio

Manchete sobre o Pix de um banco que voltou depois de seis dias de interrupção.

- **Resumo** — “O Pix do banco voltou após seis dias fora do ar. Para quem tentou pagar durante a interrupção, ainda resta conferir o destino da transferência.” Comente se o resumo identifica o banco e o período sem prometer indenização.
- **Desmistificação** — “O serviço voltou a aceitar pagamentos. Isso, por si só, não mostra se uma transferência feita durante a falha chegou ao destino.” O parecer pode apontar que a MALICE confundiu a situação do sistema com a da operação.
- **Na Prática** — “Antes de repetir o Pix, confira o extrato e confirme o recebimento com o destinatário. Se houve débito sem confirmação, guarde o comprovante e procure o banco.” Motivo da alteração sugerida — “Faltava uma pausa antes da segunda tentativa para evitar pagar duas vezes.”

## Registro no painel

1. Confira o ambiente e o corte em `/admin/triagem2/`. Diferencie a fila operacional do estudo comparativo. Conte textos prontos, propostas por parte, rascunhos e votos confirmados. Sem parecer da MALICE, identifique a sugestão automática do portão como tal.
2. Em simulação, trabalhe fora do formulário. Mudar notas ou sair de um campo de parecer pode gravar um rascunho. Preserve o que o Hil já editou.
3. Com pedido de edição, clique no texto ou em **Editar**. Preencha **Por que o texto precisava mudar?** e salve. Confira o selo **editado** e releia. O texto do editor passa a valer para o site. O original fica no histórico. O limite é de 2.500 caracteres por texto e 1.000 por justificativa ou parecer.
4. Confira as três notas e os três campos **Seu parecer** antes de **Confirmar as 3 notas**. A confirmação tira a notícia da fila. Confira o contador e o próximo título. Em caso de falha ou conflito, releia o estado salvo antes de repetir. Títulos iguais podem corresponder a períodos diferentes.
5. Informe notícias confirmadas, notas, pareceres, edições justificadas e pendências. Sinalize alertas vencidos e repetições para a seleção. A sugestão de publicação considera o mínimo por campo, atualmente 3. Preserve a nota merecida. Concluir a tríplice deixa a escolha da edição para uma etapa separada.

Ao terminar, passe a `reservo-estudos` o corte, os totais de notícias esperadas e confirmadas, de notas e de pareceres por campo e os IDs com pendências. Conte como confirmada apenas a notícia salva com as três notas. Uma fila vazia isolada não prova que a geração terminou.
