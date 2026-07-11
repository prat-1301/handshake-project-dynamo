#!/bin/bash
set -u

mkdir -p /logs/verifier

if pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json; then
  printf '1\n' > /logs/verifier/reward.txt
else
  printf '0\n' > /logs/verifier/reward.txt
fi
