#!/bin/bash
set -e
for i in $(seq 1 10); do curl -fs http://localhost:${PORT:-5000}/health && exit 0; sleep 3; done
exit 1
