#!/usr/bin/env bash
# Executa o Graphify deste repositório sem backend remoto.
# Uso: tools/graphify/run.sh extract . --code-only
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
cd "$ROOT"

export GRAPHIFY_BACKEND=none
export GRAPHIFY_NO_AUTO_REFRESH="${GRAPHIFY_NO_AUTO_REFRESH:-1}"

if [[ -x "$ROOT/.tools/graphify/bin/graphify" ]]; then
  exec "$ROOT/.tools/graphify/bin/graphify" "$@"
fi

if command -v graphify >/dev/null 2>&1; then
  exec graphify "$@"
fi

echo "graphify não encontrado. Instale com: uv tool install graphifyy==0.9.131" >&2
echo "ou: python3 -m venv .tools/graphify && .tools/graphify/bin/pip install -r tools/graphify/requirements.txt" >&2
exit 1
