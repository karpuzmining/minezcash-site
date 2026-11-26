#!/usr/bin/env bash
# Copy the pool directory data from the umbrella repo and rebuild data/pools.json.
# Usage: scripts/sync-pools.sh [path-to-minezcash-repo]   (default: ../minezcash)
set -euo pipefail
SRC="${1:-../minezcash}/data/pools.yaml"
cp "$SRC" data/pools.yaml
python3 scripts/build_pools.py
echo "Synced pools.yaml and rebuilt data/pools.json"
