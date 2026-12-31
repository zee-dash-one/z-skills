---
name: reservo-corte
description: >-
  Selecione Entra ou Sai por setor no Corte do Preparo Urbano e explique divergências com a MALICE. Confira limites e decisões antes de fechar.
license: MIT
metadata:
  version: "1.0.0"
  author: Z Server
  hermes:
    tags: [Preparo Urbano, Reservo, Notícias, MALICE]
---
# Reservo · Corte por setor

Confira ambiente, lote, Triagem fechada e modo autorizado. Ao simular, liste as decisões no chat. Compare com a proposta da MALICE para o setor atual. Use 60% de relevância comercial e 40% de preparo urbano como critério editorial. Prefira uma ação útil e distinta para a família à repetição de uma manchete forte.

Em `/admin/corte/`, avalie apenas os cards da rodada aberta. O destaque da MALICE é uma sugestão. **Sem decisão** significa que ainda falta o voto. Preserve decisões já gravadas, salvo pedido de revisão delas.

1. Compare as candidatas do setor e a edição inteira. Uma notícia **Alto** pode sair por repetição. Uma **Aceitável** pode entrar se trouxer uma orientação útil ausente das demais. Um caso estrangeiro vale quando a técnica se transfere à rotina brasileira.
2. Conte as escolhas anteriores junto com as novas. Em uma troca no limite, registre a saída autorizada antes da entrada. Selecione de **1 a 6 por setor**, com **16 a 36 no total**, conforme a regra atual do painel. Respeite o teto de seis do Hil. Confira os limites exibidos na rodada. Se faltarem boas opções, comunique a lacuna. Verifique classificações estranhas, como abono salarial em Segurança por causa da palavra “saque”. Relate a troca sugerida antes de mover, pois a mudança pode invalidar o parecer daquele setor.
3. Com autorização para preencher, marque **Entra** ou **Sai** individualmente. A escolha salva na hora e pode atingir manchetes agrupadas. **Sai** deixa o card fora desta edição e preserva a notícia. Se o Hil pediu uma prévia dos cortes, aguarde a decisão dele antes de marcar as saídas.
4. Quando mudar a sugestão, confira o título novamente, escreva em **Por que sua escolha difere da MALICE?** e clique em **Salvar meu motivo**. Confira a mensagem de sucesso e releia o texto salvo. O voto e a justificativa são gravações separadas.

Exemplos de motivo — “Conferir o imóvel antes de pagar o sinal evita perder a reserva das férias.” “A outra matéria já identifica as quatro cidades afetadas.”

## Saída

Confira entradas, saídas, indecisas, sugestões ausentes e divergências justificadas por setor. Cada card vale uma decisão, mesmo com vários IDs. Atingir o mínimo pode deixar cartões indecisos. Resolva as lacunas antes do fechamento ou relate a exceção solicitada pelo Hil. Preserve o corte aberto quando ele pediu só a seleção.

Com fechamento autorizado, confira o identificador retornado, o total e a distribuição. Se a resposta for incerta, releia o estado antes de repetir. Passe o identificador, a hora e os totais para `reservo-estudos` na etapa Corte. A geração dos textos e a proposta da Tríplice têm confirmações próprias.
