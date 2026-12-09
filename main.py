"""Write one sentence proving the writer is human to /output/entry.txt.

Deterministic: the same bytes on every run. Stdlib only, no network.
"""

import os

ENTRY = "I still rehearse phone calls in the shower and then freeze when someone actually picks up."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
