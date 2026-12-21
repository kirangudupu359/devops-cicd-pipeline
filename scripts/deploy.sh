#!/bin/bash
set -e
IMAGE=$1
# save previous for rollback
docker inspect taskapp --format '{{.Config.Image}}' > /tmp/previous_image.txt 2>/dev/null || true
docker pull "$IMAGE"
docker rm -f taskapp 2>/dev/null || true
docker run -d --name taskapp -p 5000:5000 -v taskdata:/app/data "$IMAGE"
bash scripts/health.sh || bash scripts/rollback.sh
