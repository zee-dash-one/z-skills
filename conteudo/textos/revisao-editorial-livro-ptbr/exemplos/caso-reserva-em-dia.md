# Caso de teste: prova do ebook Reserva em Dia, capítulo 1

Primeiro teste real da skill, em 07/12/2026.

- **Texto:** prova em PDF de `hilderney/custo-zero`, pasta `produtos/reserva-em-dia/produto/ebooks/provas/como-manter-a-reserva-da-casa-em-dia/` (capítulo 1 nas pp. 4 a 9), extraída com `pdftotext`, e a fonte aprovada `produtos/reserva-em-dia/produto/ebooks/final/cap01_final.md`. Nada foi alterado no custo-zero.
- **Gabarito:** relatório de revisão editorial do Writer sobre a mesma prova (81 itens no total, 58 no capítulo 1).
- **Comandos:**
  ```bash
  python3 scripts/prose_stats.py prova.txt --paginas 4-9
  python3 scripts/check_tells.py prova.txt --paginas 4-9
  python3 scripts/check_copyedit.py prova.txt --paginas 3-10 --prova --termos fardo/pacote loja/mercado
  python3 scripts/compare_sources.py cap01_final.md prova.txt --paginas-prova 4-9
  python3 scripts/build_review_docx.py --texto cap01_final.md --edicoes log.json --saida cap01.docx
  ```

## Resultado

Dos **58 itens do capítulo 1** no relatório do Writer:

| Quem pegou | Itens | Exemplos |
|---|---|---|
| **Scripts** | 19 (33%) | 1ª frase longa (22 palavras); "ficar sabendo"; ecos "ocorre… ocorreria", "alemão… Alemanha", "manhã seguinte… amanhecer"; "o mesmo levantamento" e "Esse detalhe" sem antecedente claro; "Só que" e "um determinado"; fardo × pacote e loja × mercado (`--termos`); possessivo "seu" ambíguo (2); "também… também", "exatamente", "bastante"; quatro frases abrindo com "Há"; anúncio "há espaço para uma surpresa"; três fechos curtos; palavra partida na virada da p. 5 para a 6; hifenização em cascata (4 linhas na p. 4, 5 na p. 5); redação diferente da linha de fontes entre .md e PDF |
| **Checklist de leitura** | 37 (64%) | referente errado ("os dois dias" eram dois casos), personagens e objetos sem preparo (irmão, vizinho, foto), dia da semana nunca dito, conta de latas que não fecha, escopo do dado (a fonte mediu algumas lojas, o texto diz "na Alemanha"), cena imaginada que parece dado, sintaxe quebrada, palavra imprecisa ("vistoso", "gasto poupado"), troca de pessoa gramatical, promessa do título × capítulo de ensaio |
| **Divergência** | 2 | ver abaixo |

Fora do capítulo, os scripts também pegaram os resíduos de prova "desta prova" (p. 3) e "Prova editorial" (rodapé), e o hífen U+2010 em 59 linhas das pp. 4 a 9, que atrapalha busca e cópia.

Os itens de leitura concentram a gravidade: 3 dos 4 itens "alta" do capítulo (o quarto é uma das divergências abaixo). É o esperado: script mede superfície, e o que pesa num livro é referente, continuidade e lógica de cena. Por isso o checklist de [estrutural.md](../referencias/estrutural.md) e [edicao-de-linha.md](../referencias/edicao-de-linha.md) ganhou itens explícitos para cada tipo que só a leitura achou.

**Achados extras dos scripts** (para o autor julgar, não estavam no relatório): ecos "passar… passaram" (§1) e "Bastaria… bastaria" (§12), que podem ser de propósito; outros demonstrativos abrindo frase ("Esse tipo de acerto", "Essas duas"); três URLs das referências quebradas na extração, a conferir no PDF; Flesch adaptado de 65,6 ("fácil"), coerente com livro de público amplo.

**Docx:** com os 58 itens do Writer como log JSON, `build_review_docx.py` ancorou 51 no `cap01_final.md` e mandou 7 para "Notas sem âncora" (itens de tipografia, de estrutura ou sobrepostos a outro). O LibreOffice abriu o arquivo com os 51 comentários; no teste menor, as alterações controladas apareceram como alterações aceitáveis/rejeitáveis.

## Divergências com o relatório (decisão do autor)

1. **"fecham o portão"** (marcado pelo Writer como erro de concordância, gravidade alta). Lido como sujeito indeterminado ("a que horas [a escola] fecha" = "fecham o portão"), está correto. A skill trata como **consulta**, não troca: se a ambiguidade incomoda, "a que horas o portão fecha".
2. **"chegar na sexta"** (marcado como regência). "Na sexta" é adjunto de tempo, não complemento de "chegar"; está certo. O script foi ajustado para não acusar "chegar em/na/no" seguido de expressão de tempo.

## O que mudou na skill por causa do teste

- Ecos sem acento e com janela de 30 palavras (para pegar "alemão… Alemanha") e por radical contido ("manhã… amanhecer").
- Grupo **referentes** no `check_copyedit.py` (demonstrativo abrindo frase, "o mesmo + nome", possessivo de 3ª pessoa) e opção `--termos`.
- `compare_sources.py` novo (fonte × prova) e checagens `--prova` (U+2010, cascata de hifens, palavra partida na virada, resíduos, URL quebrada).
- Leitura da prova: junta palavra hifenizada no fim da linha, ignora fólio, mantém o parágrafo inteiro entre páginas e separa a chamada de nota colada ao ponto ("vendas.2").
- Fecho curto até 8 palavras (pegou "O preço da etiqueta era igual para ambos.").
- Falsos positivos cortados: "Se" condicional no início da frase não é próclise; "chegar na sexta".
- Checklist estrutural ganhou: promessa do título × entrega, continuidade e linha do tempo, fato × cena imaginada, escopo do dado.
