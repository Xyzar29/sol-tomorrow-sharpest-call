"""SOL Tomorrow: The Sharpest Call Wins.

Writes the one SOL price call for tomorrow to /output/entry.txt.
Deterministic, no network: the call is fixed at build time from the
4 Dec 2026 tape (SOL ~$66.50, 7-day range $64.45-$73.65, Dec 3 low
$62.35, three straight lower highs since $73.65).
"""

import os

CALL = (
    "SOL prints $63.50 tomorrow: three straight lower highs since $73.65, "
    "the $62.35 low gets retested as weekend liquidity thins, and every "
    "bounce is sold into $70. A daily close above $69.05 voids it."
)


def main() -> None:
    # Gate check: the sealed scorer only accepts 1-300 non-blank chars.
    if not 1 <= len(CALL) <= 300 or not CALL.strip():
        raise SystemExit(f"call fails gate at {len(CALL)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {len(CALL)} chars to {path}")


if __name__ == "__main__":
    main()
