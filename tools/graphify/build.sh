#!/usr/bin/env bash
# Gera o grafo local de z-skills sem enviar Markdown a um backend remoto.
# 1) extract indexa código e scripts; com GRAPHIFY_BACKEND=none não chama LLM.
# 2) update faz o quick-scan AST dos .md (SKILL.md, fluxos, referências, .docs).
# Não use --code-only: isso grava code_only=true e o update deixa de ler os .md.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"
RUN="$ROOT/tools/graphify/run.sh"

"$RUN" extract . --force --no-cluster
"$RUN" update . --force
"$RUN" cluster-only . --no-label
echo "Grafo em graphify-out/graph.json"
