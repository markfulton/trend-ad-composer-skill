#!/usr/bin/env python3
import argparse
import json
import os
import sys
import requests


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_min_shape(payload: dict):
    required = [
        "client_id",
        "batch_id",
        "generated_at",
        "research_context",
        "ad_variations",
        "generation_metadata",
    ]
    missing = [k for k in required if k not in payload]
    if missing:
        raise ValueError(f"Missing required keys: {missing}")
    if not isinstance(payload.get("ad_variations"), list) or len(payload["ad_variations"]) == 0:
        raise ValueError("ad_variations must be a non-empty list")


def main():
    ap = argparse.ArgumentParser(description="Submit ad batch JSON to ingest endpoint")
    ap.add_argument("--json-file", required=True, help="Path to JSON payload file")
    ap.add_argument("--dry-run", action="store_true", help="Validate and print payload summary only")
    ap.add_argument("--timeout", type=int, default=180, help="Request timeout seconds (default: 180)")
    args = ap.parse_args()

    endpoint = os.getenv("ADS_INGEST_ENDPOINT")
    api_key = os.getenv("ADS_INGEST_API_KEY")

    if not endpoint or not api_key:
        print("Missing ADS_INGEST_ENDPOINT or ADS_INGEST_API_KEY", file=sys.stderr)
        sys.exit(2)

    payload = load_json(args.json_file)
    validate_min_shape(payload)

    if args.dry_run:
        print(json.dumps({
            "client_id": payload.get("client_id"),
            "batch_id": payload.get("batch_id"),
            "variations": len(payload.get("ad_variations", [])),
            "endpoint": endpoint,
        }, indent=2))
        return

    headers = {
        "x-api-key": api_key,
        "Content-Type": "application/json",
    }

    resp = requests.post(endpoint, headers=headers, json=payload, timeout=args.timeout)
    print(f"HTTP {resp.status_code}")
    try:
        print(resp.text[:2000])
    except Exception:
        pass
    resp.raise_for_status()


if __name__ == "__main__":
    main()
