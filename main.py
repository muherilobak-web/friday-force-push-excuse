"""Context Ate Never — a Friday force-push excuse in one line.

Writes the excuse to entry.txt inside MAKEFUN_OUTPUT_DIR when that
environment variable is set, otherwise to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
import stat

EXCUSE = (
    "Sorry, I force-pushed main Friday: context compression ate the "
    "word 'never,' confidence stayed 0.98, reflog kept the receipts."
)


def main():
    """Write the excuse line to entry.txt and make it world-readable."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
