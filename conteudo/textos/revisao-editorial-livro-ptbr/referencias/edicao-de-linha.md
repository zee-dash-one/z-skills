# Edição de linha

Etapa 2, com a estrutura já combinada. Parágrafo por parágrafo, sempre a serviço da voz do autor. Defina o peso com ele: **leve** (erros e melhorias claras), **médio** (enxugar e esclarecer) ou **pesado** (refazer frases e parágrafos). O padrão é leve.

## Checklist, parágrafo a parágrafo

A pergunta vem primeiro; a correção é sugestão e a voz do autor manda.

### Clareza
- **Quem faz o quê?** Sujeito e verbo fáceis de achar. "Foi o barulho do sino que a acordou" vira "O sino a acordou", a não ser que o atraso seja o efeito.
- **Referentes.** Todo "ele", "ela", "seu", "esse detalhe", "o mesmo levantamento", "a lista" aponta para uma coisa só, já apresentada e próxima. Duas mulheres na mesma cena é onde quebra: use o nome ou "a primeira". `check_copyedit.py` marca demonstrativos no início de frase, "o mesmo + nome" e possessivos de 3ª pessoa para você ler.
- **Sequência.** Ações na ordem em que acontecem, causa antes do efeito. "Antes de sair do trabalho, você podia passar na feira" pede conferir se a ordem é possível.
- **Modificador solto.** "Correndo para o ônibus, a chuva a molhou": quem corria era a chuva.
- **Sintaxe que trava.** Período que empilha verbos sem sujeito claro ("Para quem abriu a porta, encontrou... e desistiu") ou junta duas ideias com um "que" que não é relativo nem conjunção. Reescreva pela ideia principal.

### Precisão
- **Concreto no lugar do geral.** "Comida" → "arroz com feijão". Um substantivo preciso vale mais que dois adjetivos.
- **Verbo forte.** Advérbio escorando verbo fraco ("andou lentamente") → um verbo ("arrastou-se"), se couber na voz.
- **A palavra certa.** Quase-sinônimo que muda o sentido ("vistoso" quando o ponto é volume), palavra com dois sentidos no contexto ("preparo" lido como culinária), palavra rara para o público ("açambarcamento"). Contradição interna ("gasto poupado").
- **Pessoa e tempo.** O texto troca de "você" para "ele", ou de pretérito para presente, sem motivo? Registre a escolha na folha de estilo.

### Economia
- **Redundância e pleonasmo.** "Manhã seguinte... amanhecer", "há dois anos atrás", "elo de ligação".
- **Rodeio.** "Começou a", "acabou por", "o fato de que", "vale ressaltar que", "ficar sabendo". Anúncio em vez de mostrar ("Nessa experiência há espaço para uma surpresa").
- **Ressalvas empilhadas e reforços.** "Bastante", "realmente", "justamente", "exatamente", "meio que". Na fala de personagem podem ser caracterização; mantenha.
- **Dizer duas vezes.** A emoção nomeada depois que a ação já mostrou. Corte o nome da emoção.

Não corte por cortar. Edição leve só tira repetição e entulho; voz exuberante mantém o tamanho.

### Ritmo
- **Tamanho da frase segue a intenção:** curta para impacto, longa para fluxo. `prose_stats.py` mostra a variação e as frases mais longas; corrija pela intenção, não alternando tamanhos mecanicamente.
- **Fim de parágrafo:** a última palavra pesa mais. Termine na imagem ou na virada, não numa oração pendurada.
- **Ecos:** mesma palavra ou radical em poucas linhas ("ocorre... ocorreria", "alemão... Alemanha"). `prose_stats.py` lista. Repetição deliberada fica.
- **Som:** rima interna sem querer ("a situação da população em questão"), cacofonia ("por cada", "boca dela"), aberturas repetidas ("Há... Há..."). Leia em voz alta.
- **Fechos curtos repetidos:** um fecho seco funciona; três no mesmo capítulo viram tique.

### Voz
- Consistente com a seção de voz da folha de estilo.
- Frase pronta ("um silêncio ensurdecedor", "coração na mão") → o detalhe que esse narrador notaria.
- **Não achatar.** Fragmento, oralidade, "a gente", próclise brasileira ("me dá"), frase longa de propósito: fica. Na dúvida, pergunte.

## Fortalecer uma frase ("deixa essa frase mais forte")

1. **Tire as ressalvas que afastam a afirmação:** "também", "só", "de certa forma", "percebi que era".
2. **Use a posição de força:** o fim da frase. A ideia mais forte vai por último, não um complemento pendurado.
3. **Afirme em vez de relatar:** "Entendi que era X" é mais fraco que dizer X.
4. **Ofereça uma gradação**, do sutil ao ousado, com o custo de cada uma, e avise sobre o arco: dita no volume máximo agora, a frase pode roubar o efeito de um fecho mais adiante.

## Formato de cada edição

O autor precisa aceitar ou recusar em segundos: onde, antes, depois e por quê.

```markdown
**cap01 · p. 5, §4** · referente
> Antes: No fechamento do caixa, os dois dias se parecem.
> Depois: No fechamento do caixa, os dois casos se parecem.
Por quê: o parágrafo falou de dois casos (cliente abastecido e produto esgotado), não de dois dias.
```

- **Categoria:** clareza, referente, precisão, economia, ritmo, pessoa, voz, diálogo, gramática, pontuação, consistência, digitação.
- **Antes/Depois:** o menor trecho que mostra a mudança no contexto, quase sempre uma frase. Corte = "Depois: (cortar)".
- **Por quê:** uma linha que diz o efeito. Nunca "soa melhor" ou "flui melhor".

Quando a correção depende da intenção do autor, pergunte:

```markdown
**cap01 · p. 6, §3** · consulta
> "O vizinho que lhe mandou a foto dos fardos fez o trajeto de carro."
Consulta: nenhum vizinho nem foto apareceu antes nesta cena, e no cap. 2 quem manda a foto é a mãe. Preparar antes, trocar por "a mãe" ou cortar?
```

**Lotes:** em ordem de parágrafo, cerca de 20 por vez, com um resumo dos padrões no topo ("referentes soltos (4), eco de 'passar' (3)"). Correções puramente mecânicas podem vir compactas, uma por linha. No .docx, cada item vira alteração controlada (se é certo) ou comentário (se é discutível).

## Antes de oferecer qualquer reescrita

Passe a sua própria sugestão pelo mesmo filtro que você cobra do autor: `check_tells.py` sobre o trecho e o catálogo da humanizacao-textual (contraste "não é X, é Y", tríade, travessão como conector, exagero). É fácil "consertar" uma frase entregando outra com marca nova.

## Skills de apoio

- **abertura-forte:** quando a abertura do capítulo precisa de opções novas.
- **artigo-longo-narrativo:** pontes narrativas entre frases e parágrafos, sem acrescentar fato.
- **sliding-narrative:** transição entre seções (A → AB → B) e do fim de um capítulo para o começo do próximo.

Elas produzem propostas. Tudo volta para o autor no formato antes/depois.
