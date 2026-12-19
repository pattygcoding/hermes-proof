#!/usr/bin/env python3
"""hermesproof — emit a self-verifying receipt that Hermes Agent built this repo."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone

VERSION = "1.0.0"
AGENT = "Hermes Agent"
AUTHOR = "pattygcoding"


def _digest(payload: dict) -> str:
    """SHA-256 over the receipt with its checksum field removed, canonical JSON."""
    body = {k: v for k, v in payload.items() if k != "checksum"}
    canonical = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(canonical).hexdigest()


def make_receipt(created_at: str | None = None) -> dict:
    receipt = {
        "version": VERSION,
        "agent": AGENT,
        "author": AUTHOR,
        "created_at": created_at
        or datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "platform": sys.platform,
        "python": platform.python_version(),
    }
    receipt["checksum"] = _digest(receipt)
    return receipt


def verify_receipt(receipt: dict) -> bool:
    if not isinstance(receipt, dict) or "checksum" not in receipt:
        return False
    return receipt["checksum"] == _digest(receipt)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--verify",
        metavar="FILE",
        help="verify a receipt JSON file (use - for stdin); exit 0 if intact",
    )
    args = parser.parse_args(argv)

    if args.verify:
        raw = sys.stdin.read() if args.verify == "-" else open(args.verify, encoding="utf-8").read()
        try:
            receipt = json.loads(raw)
        except json.JSONDecodeError as exc:
            print(f"INVALID: not JSON ({exc})", file=sys.stderr)
            return 2
        if verify_receipt(receipt):
            print(f"OK: receipt is intact (created {receipt.get('created_at')})")
            return 0
        print("TAMPERED: checksum mismatch", file=sys.stderr)
        return 1

    print(json.dumps(make_receipt(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
