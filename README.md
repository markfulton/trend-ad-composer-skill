# Trend Ad Composer Skill (Public)

Public export of the Trend Ad Composer skill files.

## Included

- `SKILL.md` — skill instructions and quality rules
- `scripts/submit_ads.py` — payload validator + POST submit helper
- `references/ad-schema.example.json` — schema shape reference
- `references/test-batch.json` — sample payload
- `references/test-batch-linkedin-trends-saas.json` — campaign-specific sample payload

## Security

No API keys are included in this repository.

Use environment variables at runtime:

- `ADS_INGEST_ENDPOINT`
- `ADS_INGEST_API_KEY`

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests

export ADS_INGEST_ENDPOINT="https://your-project.supabase.co/functions/v1/ingest-ads"
export ADS_INGEST_API_KEY="ak_your_key_here"

python3 scripts/submit_ads.py --json-file references/test-batch.json --dry-run
```

Then submit live:

```bash
python3 scripts/submit_ads.py --json-file references/test-batch.json
```
