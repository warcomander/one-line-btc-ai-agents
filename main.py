#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents.

The entry is a single-sentence prediction for the week ahead, written
verbatim to /output/entry.txt with no trailing newline, so the gate sees
exactly one line of 1-280 characters.

The line is built on the week's real news: Bitcoin fell to a two-year low
near $50,000 on 3-4 December 2026 as markets panicked over AI and quantum
fears, while AI agents are already spending real money - buying data,
renting compute and paying other agents in satoshis over Lightning. The
prediction commits to a specific, surprising outcome: the dip gets bought
not by a fund or a human, but by an agent, with money it earned from
another agent.
"""

import os

ENTRY = (
    "Next week, while humans panic-sell Bitcoin over a quantum scare "
    "nobody can explain, an AI agent will buy the dip with money it "
    "earned doing another agent's homework."
)


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry length {len(text)} is outside 1-280 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
