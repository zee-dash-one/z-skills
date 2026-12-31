---
name: reservo-estudos
description: >-
  Confira os estudos de fechamento da Triagem, Corte e Tríplice do Preparo Urbano. Compare os agentes com o Hil, explique os gráficos e diagnostique cobertura parcial sem repetir a votação.
license: MIT
metadata:
  version: "1.0.0"
  author: Z Server
  hermes:
    tags: [Preparo Urbano, Reservo, Estudos, MALICE]
---
# Reservo · conferência dos testes por edição

Em cada passagem, examine só a etapa pedida e as pendências já registradas. Use leitura. Em simulação ou com etapa aberta, informe que ainda não há novo fechamento. Uma contagem de prévia não entra no histórico. Se o escopo for apenas consultar, pare após o diagnóstico.

## Onde conferir

Use **Estudos** em `/admin/studies/`, filtro da edição, e **Como ler este gráfico**. A fonte do painel é `GET /api/admin/studies/execucoes`. Teste N corresponde à edição N. O ID interno do corte pode ser outro. Preserve a numeração e exclua rodadas avulsas e cortes descartados da comparação. O Teste 0 é histórico.

Para novas edições, a tela consolidada aguarda publicação e vínculo inequívoco com o corte. Antes disso, mostre os resultados já comprovados no espelho, com fração e percentual, e identifique o que falta para a comparação. A ausência no gráfico não invalida o fechamento. Marque a edição como **a vincular** se necessário. Sem acesso à evidência, registre **não verificado**. Nunca publique para fazer o teste aparecer.

## Triagem · quem votou como o Hil?

- Em `/admin/studies/agent-triage/`, conte coincidências exatas de Alto, Aceitável e Baixo sobre votos comparáveis. Mostre também o total esperado e acertos por classe. Explique se a vantagem veio de reconhecer altos ou descartar baixos.
- O fechamento no espelho preserva `rodadas_triagem.votos_json` antes de retirar os baixos. Reconcilie IDs únicos, votos revisados, sugestões ausentes e complementações. A medição inicial em `medicao_json.valor` é ordinal e dá crédito parcial. Para dizer quantos votaram igual, compare os rótulos exatos dos pares, sem usar esse valor como percentual de acertos. O vínculo `corte_id` pode aguardar o fechamento do Corte. Depois confira os lotes de `estudos_triagem_modelos`.

## Corte · quem escolheu as mesmas pautas?

- Consulte `GET /api/admin/corte/historico?id=<corte>`. Confira setores, decisões, sugestões e medição do mesmo fechamento. Verifique o vínculo com os votos da Triagem.
- Em `/admin/studies/agent-cut/`, conte uma decisão por card agrupado. Separe a concordância geral da MALICE da comparação entre agentes nos setores com pelo menos uma entrada e uma saída. Informe se os convidados receberam o número de vagas. Sem disputa, não há classificação comparável.

## Tríplice · qual campo merece revisão?

- Confira o corte em `GET /api/admin/triagem2/estudo`. Filtre os itens e as lacunas pelo corte. Cada notícia precisa de originais, finais, três notas e três pareceres. Confira os motivos das edições. Para N notícias, espere N avaliações por campo, 3 × N no total.
- Em `/admin/studies/agent-triple/`, compare médias de 1 a 5 por campo. Use um parecer para explicar a menor média e sugerir uma melhoria. Semelhança de palavras mede retenção. Mantenha-a fora das notas e não invente notas para textos alternativos.

## Quando considerar pronto

Distinga **fechamento salvo**, **medição disponível** e **comparação completa**. Para Corte e Tríplice, confira `estudos_execucoes` por corte e etapa, com estado `feito`, e os lotes de `estudos_modelos` da mesma base. Os cálculos são assíncronos. Um modelo pendente não impede a próxima tarefa editorial autorizada. Se faltar o fechamento, resolva a identificação do lote antes de avançar.

Compare agentes na mesma amostra completa. Informe lotes prontos/esperados, falhas e modelos de fora. Agregue por soma dos acertos sobre soma dos casos, ou pela soma das notas sobre o total de campos. Não transforme ausência em zero. Após reabertura descarte da análise resultados da base anterior.

Diferencie votos históricos, inferências, simulações do Reservo e respostas refeitas às cegas, inclusive quando só havia manchete. Para recuperar lacunas sob pedido, preserve os originais, use o runner do cockpit para MALICE ou OpenCode e omita votos, motivos e desfechos da entrada. Guarde as novas respostas separadas. Confira a tarefa e a tentativa vigente antes de repetir. Atraso ou alerta não prova falha.

Devolva uma linha por etapa com teste, amostra, resultado, explicação, limite e próxima ação. Exemplo — “Triagem em processamento. Dois de três lotes prontos. Ainda falta comparar os baixos. Conferir o lote restante sem votar de novo.”
