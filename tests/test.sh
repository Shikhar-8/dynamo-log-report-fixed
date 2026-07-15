#!/bin/bash
set -uo pipefail

# Ensure the verifier logs directory exists
mkdir -p /logs/verifier

# Run pytest using the pre-baked dependencies and write the CTRF report
pytest /tests/test_outputs.py --json-ctrf=/logs/verifier/ctrf.json -rA

if [ $? -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
