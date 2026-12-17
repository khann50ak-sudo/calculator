#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
image="${1:-calculator:ci}"
out_dir="$(mktemp -d)"
docker run --rm -v "$PWD/smoke:/data:ro" -v "$out_dir:/out" "$image" /data/smoke.csv /out/smoke-results.csv
python3 scripts/compare_csv.py "$out_dir/smoke-results.csv" smoke/smoke.expected.csv
