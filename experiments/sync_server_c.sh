#!/bin/bash
# Copy every text result, log and script from GPU server c into experiments/server_c (no models, audio, envs or keys). Safe to rerun: only adds/updates.
cd "$(dirname "$0")"
rsync -a -e "ssh -p 11183" --prune-empty-dirs \
  --exclude env/ --exclude .hf_home/ --exclude .cache/ --exclude __pycache__/ --exclude '*api_key*' --exclude .env --exclude '*.pem' \
  --include '*/' --include '*.json' --include '*.jsonl' --include '*.log' --include '*.csv' --include '*.md' --include '*.txt' \
  --include '*.py' --include '*.sh' --include '*.yaml' --include '*.bak' --exclude '*' \
  root@91.150.160.38:/workspace/stt/ server_c/
