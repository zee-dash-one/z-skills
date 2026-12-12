# Atribuições e licenças

Esta skill é uma **localização** para o português brasileiro, não uma tradução. Ela adapta ideias, estrutura e código de quatro skills abertas, todas sob licença MIT. As quatro licenças permitem usar, copiar, modificar e redistribuir, desde que o aviso de copyright e o aviso de permissão acompanhem as partes substanciais. Por isso os avisos completos estão abaixo, e cada script derivado traz no cabeçalho a origem e o copyright.

As licenças foram conferidas em 07/12/2026 no arquivo LICENSE de cada repositório e nos cabeçalhos das pastas usadas. Nenhuma pasta tinha licença própria diferente da raiz.

| Fonte | Commit conferido | O que entrou aqui | Como |
|---|---|---|---|
| [nuwrldnf8r/book_editor_skill](https://github.com/nuwrldnf8r/book_editor_skill) (`book-editor/`) | `55abf13` | Pipeline em etapas (triagem, estrutural, linha, voz, copidesque, prova), leitura fria, diagnósticos de abertura e fecho, lentes de voz, tabela trocar × propor; `prose_stats.py` e `check_tells.py` | Ideias reescritas em pt-BR; scripts derivados e reescritos para o português (sílabas, Flesch de Martins et al., catálogo da humanizacao-textual) |
| [lfurze/claude-skills](https://github.com/lfurze/claude-skills) (`book-editor/`) | `1f2c647` | Saída .docx com alterações controladas e comentários; o que vira alteração × comentário em cada etapa; calibração e trabalho por blocos; guia de estilo | Referência técnica reescrita; `build_review_docx.py` segue essa abordagem com código novo |
| [magnus919/agent-skills](https://github.com/magnus919/agent-skills) (`copy-editor/`) | `b96d682` | Briefing, folha de estilo, log de consultas, checklist de entrega; trocar, consultar, deixar ou escalar; delegação a subagentes | Modelos adaptados ao português e à norma brasileira |
| [danjdewhurst/story-skills](https://github.com/danjdewhurst/story-skills) (`skills/line-editing/`) | `5176568` | Formato de nota antes/depois com motivo em uma linha, lotes de ~20 edições, checklist de linha e de prova | Formato e checklist reescritos com exemplos em pt-BR |

**Fontes excluídas:** nenhuma. Os quatro repositórios têm licença MIT.

**O que é original deste repositório:** todo o conteúdo de norma brasileira (Acordo de 2009, crase, regência, concordância, colocação pronominal, vícios, números e unidades, travessão e aspas), as obras de referência brasileiras, `check_copyedit.py`, `compare_sources.py`, `textutil.py`, os testes e o caso Reserva em Dia. O catálogo de marcas de IA vem da nossa skill `humanizacao-textual`, que credita as próprias fontes.

---

## nuwrldnf8r/book_editor_skill

```text
MIT License

Copyright (c) 2026 Gavin

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## lfurze/claude-skills

```text
MIT License

Copyright (c) 2025 Leon Furze

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## magnus919/agent-skills

```text
MIT License

Copyright (c) 2026 Magnus Hedemark

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## danjdewhurst/story-skills

```text
MIT License

Copyright (c) 2026 Daniel Dewhurst

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

