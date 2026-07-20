#!/usr/bin/env bash
set -eo pipefail

mkdir -p /logs/verifier

# Run pytest directly without runtime installs
if pytest --ctrf /logs/verifier/ctrf.json tests/test_outputs.py; then
    echo "1" > /logs/verifier/reward.txt
else
    echo "0" > /logs/verifier/reward.txt
fi
