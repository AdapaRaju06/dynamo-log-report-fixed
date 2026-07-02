#!/bin/bash
set -euo pipefail

# Run test suite via plain pre-baked environment pytest
pytest /app/tests/test_outputs.py --json-report --json-report-file=/logs/verifier/ctrf.json

if [ $? -eq 0 ]; then
    mkdir -p /logs/verifier
    echo 1 > /logs/verifier/reward.txt
else
    mkdir -p /logs/verifier
    echo 0 > /logs/verifier/reward.txt
fi