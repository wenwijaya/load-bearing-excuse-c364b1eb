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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
