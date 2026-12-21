#!/bin/bash
set -e
PREV=$(cat /tmp/previous_image.txt)
docker rm -f taskapp 2>/dev/null || true
docker run -d --name taskapp -p 5000:5000 -v taskdata:/app/data "$PREV"
bash scripts/health.sh
