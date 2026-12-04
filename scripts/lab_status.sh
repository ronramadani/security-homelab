#!/usr/bin/env bash
# Quick health check for the purple-team lab containers.
set -euo pipefail

echo "[*] docker compose ps"
docker compose ps

echo
echo "[*] recent suricata alerts (if eve.json is mounted)"
if [[ -f suricata-logs/eve.json ]] || docker compose exec -T suricata test -f /var/log/suricata/eve.json 2>/dev/null; then
  docker compose exec -T suricata sh -c 'tail -n 50 /var/log/suricata/eve.json | grep -i alert || true'
else
  echo "suricata eve.json not available yet"
fi
