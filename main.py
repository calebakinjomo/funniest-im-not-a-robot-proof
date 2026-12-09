"""Write one sentence proving the writer is human to /output/entry.txt.

Deterministic: the same bytes on every run. Stdlib only, no network.
"""

import os

ENTRY = "I still rehearse phone calls in the shower and then freeze when someone actually picks up."


def main():
    # Fail loudly if the entry ever breaks the bounty gate.
    assert 1 <= len(ENTRY) <= 250, "entry fails character gate"
    assert len(ENTRY.split()) <= 25, "entry exceeds 25 words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
