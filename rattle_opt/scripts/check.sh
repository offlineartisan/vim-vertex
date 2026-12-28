#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RATTLE_OPT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_ROOT="$(cd "$RATTLE_OPT_DIR/.." && pwd)"
DISK_CACHE="${RATTLE_BAZEL_DISK_CACHE:-$HOME/.cache/rattle-bazel-disk-cache}"

cd "$RATTLE_OPT_DIR"
bazel test --disk_cache="$DISK_CACHE" --local_resources=cpu=4 --nocache_test_results //...
bazel build --disk_cache="$DISK_CACHE" --local_resources=cpu=4 //:vertex_bridge //:libvertex_rattle.so

mkdir -p build
cp -f bazel-bin/libvertex_rattle.so build/

cd "$REPO_ROOT"
python3 rattle_opt/py_harness/test_rattle_ffi.py
echo "CHECK_OK: vim-vertex"
