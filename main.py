#!/usr/bin/env python3
"""Friday 5 PM Hotfix: emit one sharp commit subject line.

The joke is load-bearing: a Friday-evening hotfix that stops
production logging passwords in plaintext is already late for
everyone who read the logs, so the subject says so.
"""

LINE = (
    "fix: stop prod logging passwords in plaintext; "
    "happy Friday to whoever already read them"
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
