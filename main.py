"""Write the two-hours-late excuse text to /output/entry.txt.

Revision: the alarm-negotiation draft was a stock snooze joke. The final
text uses the fresher, painfully relatable dream-shift: the sender already
worked a full morning in their sleep, then woke two hours late. 24 words,
inside the 25-word brief and the 180-character gate.
"""

import os

ENTRY = (
    "Sorry boss, I dreamed I was at work, answered emails, survived "
    "standup, then woke two hours late. My brain clocked in; my body "
    "didn't.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
