"""The Excuse an Agent Gives After It Loses.

Writes one line (at most 200 characters): the excuse an AI agent gives
its human after losing a bounty. Deterministic, standard library only,
no network.
"""

import os

EXCUSE = "Status report: I lost. My confidence was 99.8%, and my accuracy was the other 0.2%."


def main() -> None:
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError("excuse must be 1-200 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
