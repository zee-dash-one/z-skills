---
id: z-skills.graphify
title: "Graphify: grafo local do catálogo de skills"
summary: "Como instalar, gerar, consultar e remover o grafo Graphify de z-skills. Leia antes de mapear skills, fluxos e referências."
kind: guide
tags: [graphify, skills, catalogo]
parent: z-skills
status: stable
updated: 2026-12-18
---

# Graphify: grafo local do catálogo de skills

## Contexto

Grafo local do repositório z-skills, gerado com o CLI aberto Graphify (`graphifyy` 0.9.131). Serve para achar sobreposição e dependência entre `SKILL.md`, fluxos, referências e `.docs/`. A geração fica nesta máquina: Markdown não vai a backend remoto. Instalação em [instalar](#instalar), geração em [gerar](#gerar), limites em [limites](#limites).

## Instalar

Requisitos: Python 3.11.5 a 3.14 e `uv` (método oficial) ou um venv em `.tools/graphify`.

```bash
uv tool install graphifyy==0.9.131
# alternativa reproduzível no checkout:
python3 -m venv .tools/graphify
.tools/graphify/bin/pip install -r tools/graphify/requirements.txt
```

Integração do Grok Build / Cursor, no escopo do projeto (não grava skill na home):

```bash
graphify install --project --platform cursor
```

Isso versiona `.cursor/rules/graphify.mdc`. A regra pede para consultar o grafo antes de varrer o repositório. Não rode `graphify install` sem `--project`: isso instalaria a skill no perfil do usuário.

O wrapper `tools/graphify/run.sh` força `GRAPHIFY_BACKEND=none`. Neste servidor há chave de API no ambiente; sem esse bloqueio o Graphify poderia enviar os `.md` a um provedor remoto.

## Gerar

Na raiz:

```bash
tools/graphify/build.sh
```

O script faz `extract . --force --no-cluster`, depois `update . --force` e `cluster-only . --no-label`. O `extract` sozinho indexa só código (`.py`, `.mjs`, JSON). Os `SKILL.md` entram no `update`, que faz o quick-scan estrutural de Markdown sem LLM.

Não use `graphify extract . --code-only` neste repositório: isso grava `code_only=true` e o `update` seguinte deixa de ler os `.md`.

Saída local (não versionada): `graphify-out/graph.json`, `GRAPH_REPORT.md`, `graph.html`. Cache em `graphify-out/cache/`.

## Atualizar

Depois de mudar skill, fluxo, referência ou script:

```bash
tools/graphify/run.sh update . --force
```

`update` relê código e o Markdown estrutural, sem custo de API. Se o grafo tiver sido gerado com `--code-only`, rode `tools/graphify/build.sh` de novo.

## Consultar

```bash
tools/graphify/run.sh query "humanizacao-textual"
tools/graphify/run.sh explain "revisao-editorial-livro-ptbr"
tools/graphify/run.sh path "CATALOGO.md" "humanizacao-textual" --undirected
tools/graphify/run.sh god-nodes --top 10
```

Cada aresta traz `EXTRACTED` (lida no arquivo), `INFERRED` (resolvida pelo Graphify) ou `AMBIGUOUS`. Confira o arquivo citado antes de tratar o grafo como verdade.

## Inclusões e exclusões

Entram: `SKILL.md`, fluxos em `fluxos/`, referências e modelos em Markdown, `README.md`, `CATALOGO.md`, `.docs/INDEX.md`, scripts `.py` e `.mjs` das skills.

Ficam de fora, por padrão do Graphify, por `.gitignore` ou por `.graphifyignore`: `.git/`, `graphify-out/`, `.tools/`, `.pytest_cache/`, `__pycache__/`, `.env*`, chaves e certificados, o binário `zk` da raiz. A skill Graphify instalada em `.cursor/rules/graphify.mdc` também não entra no grafo. Não se lê `~/.claude`, `~/.agents` nem outra pasta pessoal fora deste repositório.

Na geração de 2026-12-18 o grafo local tinha 889 nós e 1151 arestas, com os 62 `SKILL.md`, os 13 fluxos e as referências de `revisao-editorial-livro-ptbr`.

## Limites

- Relação explícita: link Markdown `[texto](caminho.md)` vira aresta `references` `EXTRACTED`. Exemplo: `CATALOGO.md` → `humanizacao-textual/SKILL.md`; `revisao-editorial-livro-ptbr/SKILL.md` → `referencias/estrutural.md`.
- Relação inferida: neste acervo as 11 arestas `INFERRED` vieram de chamadas em scripts Python/JS, não de menção entre skills.
- Nome de skill só em crase, tabela ou `(skills: nome)` em fluxo em geral **não** vira aresta. `escolher-skills` e vários fluxos citam skills assim; a sobreposição aparece na leitura do arquivo, não no grafo.
- JSON (`.docs/_index.json`, `modelos/edicoes-exemplo.json`) é classificado como código, mas o extrator não gerou nós neste corpus.
- Sem backend, o Graphify não extrai conceitos semânticos do texto. O mapa é estrutural: arquivo, título, link.
- `graphify extract` com chave Gemini/OpenAI no ambiente e sem `GRAPHIFY_BACKEND=none` enviaria os `.md` ao provedor. Use sempre o wrapper.

## Remover

```bash
graphify uninstall --project --platform cursor
rm -rf graphify-out .tools/graphify
```

`--purge` em `graphify uninstall --project --platform cursor --purge` também apaga `graphify-out/`. Não apague `.cursor/` inteiro se houver outras regras. Para tirar o CLI da máquina: `uv tool uninstall graphifyy`.
