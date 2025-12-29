#!/usr/bin/env bash
set -e
pytest -q
rc=$?
if [ $rc -eq 0 ]; then
  echo "TEST PASSED"
else
  echo "TEST FAILED"
fi
exit $rc
