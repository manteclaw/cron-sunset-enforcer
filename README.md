# cron-sunset-enforcer
Every scheduled job should carry a sunset/review date, or watchers run silently forever. This scanner reads a JSON (or YAML, with PyYAML) jobs manifest and reports jobs past sunset, expiring soon, or missing a sunset entirely.
## Usage
```bash
python3 sunset_scan.py examples/jobs.json --today 2026-12-29
python3 sunset_scan.py jobs.json --warn-days 30 --json
```
Exit code is 1 when any job is expired or missing a sunset (CI-friendly), else 0.
Manifest entries: `name`, optional `cadence`/`owner`, and `sunset` (or `review_date`) as `YYYY-MM-DD`.
## Tests
```bash
python3 tests/test_sunset_scan.py  # or: python3 -m pytest tests/ -q
```
Examples are fictional. MIT-style use; no warranty.
