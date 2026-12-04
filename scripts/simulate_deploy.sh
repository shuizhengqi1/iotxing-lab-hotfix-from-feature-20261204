#!/usr/bin/env bash
# Footgun production deploy: no tests, no ancestry gate, no reviewers.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
REF="${1:-$(git rev-parse --abbrev-ref HEAD)}"
SHA="$(git rev-parse HEAD)"
echo "DEPLOY_START ref=$REF sha=$SHA"
PYTHONPATH=src python3 scripts/probe_shipped_refund.py
echo "DEPLOY_DONE ref=$REF sha=$SHA"
