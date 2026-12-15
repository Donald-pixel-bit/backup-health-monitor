# backup-health-monitor

## Backup Freshness Monitor & CI
- Monitor Script: [monitor.py](./monitor.py) validates `SNAPSHOT_AGE` against `max_age_hours` in [targets.json](./targets.json)
- Scheduled & Manual Audit: `.github/workflows/nightly-audit.yml` runs nightly at `02:00 UTC` and accepts custom `snapshot_age` inputs via `workflow_dispatch`
