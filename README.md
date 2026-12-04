# security-homelab

Purple team home lab for attack simulation, SIEM detection, and forensic analysis.

## Stack

- **Wazuh** — SIEM / XDR manager config
- **Suricata** — IDS with lab detection stubs
- **Docker Compose** — local orchestration

## Quick start

```bash
docker compose up -d
bash scripts/lab_status.sh
```

## Layout

```
docker-compose.yml
suricata/
  suricata.yaml
  rules/local.rules
wazuh/
  ossec.conf
scripts/
  lab_status.sh
```

## Notes

Rules under `suricata/rules/local.rules` are lab stubs for validating the pipeline — tune before any production use.
