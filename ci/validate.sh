#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
while IFS= read -r -d '' f; do
  python3 -m py_compile "$f"
done < <(find airflow/include airflow/plugins -name '*.py' -print0)
