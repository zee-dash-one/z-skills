# Voz e marcas de IA

Etapa 3, depois da linha: não adianta limpar marca de IA de prosa que ainda vai ser reestruturada.

## Princípio

O revisor é microscópio, não autor. Prioridades, nesta ordem: preservar a voz do autor; preservar a verdade emocional; preservar cena e detalhe concreto; melhorar estrutura, fluxo, ritmo e clareza; tirar resíduo de IA só quando ele enfraquece a prosa.

## Procedimento

1. **Descubra a voz.** Leia trechos que o autor aprovou (capítulos anteriores, posts, a nota ao leitor) e anote na folha de estilo: tamanho de frase, registro, humor, o que a voz nunca faz. Se houver amostra real, ela manda nas escolhas finas.
2. **Rode `check_tells.py`.** Ele usa o catálogo da **humanizacao-textual**:
   - **Resíduo** (falha, exit 1): sobra de chat ou de modelo ("Espero que ajude", "[inserir...]", "--" como travessão). Nunca vai para o leitor.
   - **Forte:** contraste "não é X, é Y" e "não apenas X, mas também Y"; rodeio antes do ponto ("A verdade é que..."); exagero ("divisor de águas", "crucial"); conclusão ou abertura em molde ("Em resumo", "Neste capítulo vamos..."); fecho de uma linha repetido.
   - **Médio:** travessão como conector na narração; negrito ou emoji decorativo; vocabulário genérico ("jornada", "potencializar", "cenário atual"); oficialês ("um determinado", "o referido") e gerundismo; autoridade vaga ("estudos mostram") e ressalva empilhada; tríade forçada.
   - **Fraco** (só pesa junto com outros): passiva sem agente, anúncio em vez de mostrar, aberturas de parágrafo repetidas, verbos de percepção.
3. **Julgue por conjunto, não por item.** Um travessão, uma palavra abstrata ou uma tríade não condenam um trecho. Um padrão repetido que achata a voz, sim: cadência uniforme, reversões polidas demais, significância inflada, fechos que explicam, falta de alguém situado falando.
4. **Proponha reescritas** no formato antes/depois de [edicao-de-linha.md](edicao-de-linha.md), com a trava factual da humanizacao-textual: números, nomes, datas, fontes, ressalvas e o argumento ficam; nada de fato, vivência, número ou chamada novos.

## Diferenças da norma brasileira que o script respeita

- **Aspas curvas “ ”** são a norma tipográfica dos livros brasileiros e ficam fora da varredura (no original em inglês, contavam como marca).
- **Travessão de diálogo** ("— Vamos embora — disse ela.") é pontuação correta de ficção em português. Só o travessão no meio da narração, usado como vírgula universal, conta como marca. Em ensaio, o travessão duplo para intercalar também é correto pela gramática; no nosso ecossistema ele é evitado por escolha de estilo e entra na folha de estilo.
- **Citações e falas** (entre aspas ou em bloco) são ignoradas: não se reescreve citação.

## Depois da voz

Todo texto que você reescreveu ou sugeriu (abertura nova, contracapa, ponte) passa pela **humanizacao-textual** como etapa final, com a leitura em voz alta e a lista de traços removidos e mantidos de propósito.
