<a id="prova"></a>
# Prova

Etapa 5, sobre o que o leitor vai ver: o PDF diagramado ou o livro montado. Não muda nada substantivo. O que pede reescrita volta para a etapa certa como consulta.

## Preparar

```bash
pdftotext prova.pdf prova.txt                 # mantém as quebras de página (\f)
python3 scripts/check_copyedit.py prova.txt --prova --paginas 4-9
python3 scripts/compare_sources.py capitulo-aprovado.md prova.txt --paginas-prova 4-9
```

Para olhar página por página, gere imagens (`pdftoppm -r 80 -png prova.pdf pg`) e confira o que texto extraído não mostra: imagem, legenda, mancha, cabeçalho.

## Checklist

**Resíduos que não podem chegar ao leitor**
- [ ] "Prova editorial", "desta prova", "rascunho", "[VERIFICAR]", "TODO", "XXX", lorem ipsum (o script procura).
- [ ] Texto de crédito ou de nota que só vale para a prova ("as imagens desta prova").
- [ ] Comentário, marca de revisão ou realce esquecido.

**Fonte × prova**
- [ ] O corpo da prova é o texto aprovado? `compare_sources.py` lista frases cortadas, sobrando e mudadas.
- [ ] Título, subtítulo, nome do autor e coleção iguais na capa, na folha de rosto, no cabeçalho, no sumário e na contracapa.
- [ ] Contracapa e texto de venda correspondem à versão aprovada.

**Tipografia e composição**
- [ ] **Hifenização:** no máximo 2 linhas seguidas terminadas em hífen (padrão usual de composição; registre se o projeto decidir outro). O script acusa cascatas de 3 ou mais.
- [ ] **Palavra partida na virada de página:** não deve acontecer (o script acusa).
- [ ] **Translineação** pela separação silábica: não deixar uma vogal sozinha no fim ou no começo da linha (a-/gua); separar rr, ss, sc, sç, xc; não separar ch, lh, nh, gu, qu. Palavra com hífen partida no hífen repete o hífen na linha seguinte (guarda-/-chuva).
- [ ] **Caractere de hífen:** o PDF deve usar o hífen comum. O HYPHEN U+2010 e o hífen condicional U+00AD atrapalham busca, cópia e leitores de tela (o script conta as linhas).
- [ ] **Viúvas e órfãs:** linha solta no topo ou no pé da página, palavra sozinha na última linha do parágrafo.
- [ ] **Rios** de espaço em texto justificado, espaçamento irregular entre palavras.
- [ ] **Fólios e cabeçalhos** certos; página em branco proposital (verso de capa) confirmada.
- [ ] Aspas, travessões, reticências e apóstrofos tipográficos e consistentes com a folha de estilo.

**Notas, referências e links**
- [ ] Toda chamada de nota tem a nota, na ordem; toda referência é chamada no texto.
- [ ] Referências no padrão escolhido (ABNT NBR 6023, se o projeto adotar).
- [ ] URLs: o script marca link quebrado por espaço na extração. Confira no PDF se o link clica e se a quebra de linha não engoliu nem inseriu hífen.
- [ ] Data de acesso das fontes digitais igual na fonte e na prova.

**Imagens**
- [ ] Imagem gerada por IA conferida em tamanho de impressão (mãos, dedos, texto dentro da imagem).
- [ ] Crédito e legenda de cada imagem; nome do autor legível sobre o fundo da capa.

## Saída

Lista por página: local, o que está, o que deveria estar, gravidade. Para o diagramador, junte num pedido só o que é regra de composição (limite de hifens, hífen comum, sem quebra na virada).
