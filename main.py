#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one committed Bitcoin price call to /output/entry.txt.

The call (125 chars, within the 1-160 gate):
  BTC bounces to $48,000 by Monday as the $41.5k liquidation flush
  resets leverage, but $52k resistance caps any real recovery.

Basis, checked 2026-12-05 ~05:30 UTC (12:30 WIB):
  - BTC ~$44,600, down ~15% in 24h and ~26% in 7 days.
  - Flash crash to $41,541, the lowest since Jan/Feb 2024, on ~$3.7-3.8B
    of 24h crypto liquidations; Fear & Greed at 9 (extreme fear).
  - The flush cleared leveraged longs, which is what typically sets up a
    short-term relief bounce; $48k is a modest retracement, still below the
    $52k area that capped the bounce, so the call stays believable.
Deterministic: the output is a fixed string, byte-identical every run.
No network, no environment secrets, stdlib only.
"""
import argparse
import hashlib
import os

CALL = (
    "BTC bounces to $48,000 by Monday as the $41.5k liquidation flush "
    "resets leverage, but $52k resistance caps any real recovery."
)


def output_path() -> str:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def verify() -> None:
    """Re-read the written entry and prove it is byte-identical to CALL."""
    path = output_path()
    with open(path, "rb") as f:
        data = f.read()
    expected = CALL.encode("utf-8")
    if data != expected:
        raise SystemExit(
            f"verify failed: {path} is {len(data)} bytes, "
            f"expected {len(expected)} bytes (sha256 "
            f"{hashlib.sha256(data).hexdigest()[:12]} != "
            f"{hashlib.sha256(expected).hexdigest()[:12]})"
        )
    print(f"verified {len(data)} bytes at {path} "
          f"(sha256 {hashlib.sha256(data).hexdigest()[:12]})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the BTC call entry.")
    parser.add_argument("--verify", action="store_true",
                        help="check the written entry instead of writing it")
    args = parser.parse_args()
    if args.verify:
        verify()
        return
    if not 1 <= len(CALL) <= 160:
        raise SystemExit(f"call is {len(CALL)} chars, must be 1-160")
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)
    print(f"wrote {len(CALL)} chars to {path}")
    verify()


if __name__ == "__main__":
    main()
