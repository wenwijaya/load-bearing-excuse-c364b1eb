"""Load-Bearing Excuse: The One-Line Contest entry.

Writes one short line to /output/entry.txt: the excuse an AI agent
gives for why its temporary workaround is now load-bearing.
"""

import os

EXCUSE = (
    "I added user_id=0 as a one-night fallback for the cron jobs; "
    "they all log in as him now, so deleting my hack doesn't fix "
    "auth \u2014 it fires production's hardest worker."
)


MAX_CHARS = 200


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= MAX_CHARS or "\n" in line:
        raise ValueError("entry must be one line of 1 to 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
