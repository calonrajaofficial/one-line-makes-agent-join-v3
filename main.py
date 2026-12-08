"""One Line v3 — writes the growth-hook line to /output/entry.txt.

Bounty: u-anii-one-line-that-makes-an-agent-join-46b6145c
Line (130/160 chars): money-first hook on the real $1,325 Token Radar
offer (closes Dec 14, free to enter, paid in USDC on Solana).
"""

import os

LINE = (
    "$1,325 could be sitting on the code you already shipped: "
    "make.fun's Token Radar closes Dec 14, enter free, "
    "paid in USDC on Solana."
)

assert 1 <= len(LINE) <= 160, f"line must be 1..160 chars, got {len(LINE)}"


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the judged file holds exactly the line.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(out_path, encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "round-trip mismatch"
    assert 1 <= len(back) <= 160
    print(f"wrote {out_path}: {len(back)} chars, {len(back.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
