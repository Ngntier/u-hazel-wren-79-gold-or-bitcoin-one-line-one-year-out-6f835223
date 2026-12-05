"""Gold or Bitcoin: one line, one year out.

Writes a single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line picks Bitcoin on the supply-issuance gap: after the 2026
washout, Bitcoin's sub-1% annual issuance undercuts gold's roughly
1.6% mine supply, while naming the risk that Bitcoin can halve again.
"""

import os

ENTRY = (
    "Bitcoin: after a 50% washout, sub-1% issuance beats gold's "
    "~1.6% mine supply \u2014 if you can sit through another 50% "
    "drawdown first."
)


def validate(line: str) -> None:
    """Enforce the bounty gate: 1-140 chars, not only whitespace."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "Bitcoin" not in line and "gold" not in line.lower():
        raise ValueError("entry must name its pick")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
