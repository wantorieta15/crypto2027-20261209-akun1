"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, specific, checkable prediction for crypto and AI in
2027 to entry.txt. Standard library only; deterministic output.
"""

import os

ENTRY = (
    "By June 2027, AI agents will place 10,000 memecoin trades per second "
    "on-chain, and the best human trader alive will look like a dial-up modem."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
