# Guia: notícia curta com nota 9,8

Este guia liga as quatro skills e os quatro fluxos de editoria adicionados ao acervo em 25/11/2026. Ele complementa as linhas da tabela no `README.md`; o detalhe de cada regra está no `SKILL.md` correspondente.

## Fila editorial do Preparo Urbano

Use o [workflow da fila](../../fluxos/fila-noticias-preparo-urbano.md) para iniciar ou retomar uma edição. O [Reservo](reservo/SKILL.md) confere a coleta e indica a etapa. Carregue uma skill por vez.

| Passo | O que conferir |
|---|---|
| 2 e 3 | [Triagem](reservo-triagem/SKILL.md) e concordância dos rótulos com os votos do Hil |
| 4 e 5 | [Corte](reservo-corte/SKILL.md) e concordância sobre quem entra ou sai |
| 6 e 7 | [Tríplice](reservo-triplice/SKILL.md) e notas de 1 a 5 com parecer por campo |
| 8 | [Entrega](reservo-entrega/SKILL.md) com o balanço e as pendências da edição |

A mesma skill de [estudos](reservo-estudos/SKILL.md) confere cada fechamento. Para redigir ou testar uma seleção antes da publicação, use o roteiro abaixo. A rubrica de 0 a 10 é separada dos estudos.

## Redação e qualidade antes de publicar

1. **Apurar** — `pesquisa-na-web` confirma número, data, órgão e URL na fonte primária.
2. **Resumo** — `resumo-noticias` escreve 3–5 frases: dado com data → alcance local → ressalva.
3. **Desmistificação** — `desmistificacao-noticias` nomeia o erro, explica a correção e limita o escopo.
4. **O que fazer** — `tecnicas-acoes-noticias` entrega 2–5 passos verificáveis, preservando os canais oficiais.
5. **Humanizar** — `humanizacao-textual` é sempre o último passo de texto; trava fatos e remove traços de escrita de IA.
6. **Testar** — `qualidade-noticias` roda a rubrica de 10 critérios e exige nota mínima por notícia (padrão 9,8).
7. **Revisão humana** — a nota é porta de qualidade adicional, nunca autorização de publicação.

## Fluxos prontos

| Fluxo | Uso |
|---|---|
| `fluxos/resumir-noticia.md` | pedido de resumo, manchete ou card |
| `fluxos/escrever-desmistificacao.md` | explicar o que um dado não quer dizer |
| `fluxos/definir-acoes-da-noticia.md` | escrever o campo "O que fazer" |
| `fluxos/avaliar-noticias-antes-de-publicar.md` | nota por notícia antes do ar |

## Rubrica e avaliador

A skill `qualidade-noticias` traz `scripts/avaliar-noticias.mjs`:

```bash
node conteudo/textos/qualidade-noticias/scripts/avaliar-noticias.mjs baseline.json proposta.json
```

Os dois JSONs precisam ter `noticias[]` com `slug`, `resumo`, `desmistificacao` e `acoes`. O script imprime a nota de cada notícia e sai com código 1 se alguma ficar abaixo da meta. Critérios: fidelidade, fonte, data, 4w, tom, correção, escopo, técnica, oficial e coesão — todos de 0 a 10, média simples.

Exemplo real: a Edição #1 do Preparo Urbano passou de menor nota 7,00 para 10,00 nas 11 notícias. Os arquivos estão em `preparo-urbano/produtos/preparo-urbano/portal/modulos/noticias/app/conteudo/avaliacao-98/`.

## Instalação e ativação

Os fluxos aqui são arquivos versionados. Para usá-los no app:

1. Instalar no cérebro do bot com `z-bots/core/hermes/install_workflows.py <home> <arquivo.md>` (ou a pasta `fluxos/`), dentro do container, pelo mesmo mecanismo usado para os demais fluxos.
2. Abrir **Fluxos de trabalho** no app e ligar cada um. Só fluxo ligado vale; desligar no mesmo menu.

`python3 tests/validar_fluxos.py` confere se todos os fluxos têm `titulo`, `quando`, 2–15 passos e só citam skills existentes no acervo.
