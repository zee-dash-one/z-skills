# .docx com controle de alterações e comentários

A entrega padrão é um .docx que o autor abre no Word, no LibreOffice ou no Google Docs e aceita ou rejeita cada mudança. Troca concreta e certa vira **alteração controlada**; pergunta, opção e explicação viram **comentário**.

| Etapa | Alteração controlada | Comentário |
|---|---|---|
| Estrutural | nenhuma | todos os pontos ("esta seção repete o cap. 3") |
| Linha | frase enxugada, redundância cortada, referente resolvido | "esse parágrafo vai para X ou para Y?" |
| Copidesque | ortografia, gramática, pontuação, consistência pela folha de estilo | "confirme esta data/nome/número" |
| Prova | só o que é erro de superfície | composição para o diagramador |

## Caminho 1: gerar a partir do texto (recomendado para .md e prova)

1. Monte o log como JSON, um item por edição ([exemplo](../modelos/edicoes-exemplo.json)):
   - `original`: o trecho exato como está no texto (a âncora);
   - `sugestao`: o texto novo; `""` para excluir; ausente ou `null` para só comentar;
   - `comentario`, `gravidade`, `categoria`, `id`: viram o texto do comentário;
   - `ocorrencia`: qual ocorrência do trecho usar, se ele aparece mais de uma vez.
2. Rode:
   ```bash
   python3 scripts/build_review_docx.py --texto cap01.md --edicoes log-cap01.json \
     --saida cap01-revisao.docx --titulo "Cap. 1, revisão de linha"
   ```
3. O script avisa quantas edições ancorou. Trecho que não achou (ou que se sobrepõe a outro) vai para uma seção "Notas do revisor sem âncora" no fim do documento, para nada se perder. Corrija a âncora e rode de novo.
4. Confira abrindo o arquivo: no LibreOffice, `soffice --headless --convert-to pdf cap01-revisao.docx` mostra o resultado com as marcas. O documento sai com o controle de alterações ligado e idioma pt-BR.

## Caminho 2: o original já é .docx

Não recrie o arquivo do autor; edite o XML dele.

```bash
mkdir work && cd work && unzip ../manuscrito.docx -d xml
# o corpo está em xml/word/document.xml
```

- **Inserção:** `<w:ins w:id="1" w:author="Revisão editorial" w:date="2026-12-07T15:00:00Z"><w:r><w:t xml:space="preserve">texto novo</w:t></w:r></w:ins>`
- **Exclusão:** `<w:del w:id="2" ...><w:r><w:delText xml:space="preserve">texto velho</w:delText></w:r></w:del>`
- **Troca:** exclusão seguida da inserção no mesmo ponto.
- **Comentário:** `<w:commentRangeStart w:id="10"/>` antes do trecho, `<w:commentRangeEnd w:id="10"/>` depois, e um run com `<w:commentReference w:id="10"/>`. O texto vai em `word/comments.xml` (`<w:comment w:id="10" w:author="..." w:date="..." w:initials="RE">`). Se o arquivo não existir, crie-o e acrescente a relação em `word/_rels/document.xml.rels` e o tipo em `[Content_Types].xml`.
- Cada `w:id` é único no documento. Preserve todos os atributos e namespaces; mexa só no texto dos runs. Atenção ao `xml:space="preserve"`.
- Reempacote: `cd xml && zip -r ../manuscrito-revisao.docx . -x ".*"`. Guarde o original intacto.

## Livro longo

Acima de 5 mil palavras, um .docx por capítulo ou por bloco de 3 a 5 mil palavras, uma etapa por vez em todos os blocos, atualizando a folha de estilo entre eles. Calibre antes: revise 1 a 2 mil palavras, mande ao autor e ajuste o peso da mão.
