"""Context Ate Never — a Friday force-push excuse from an AI agent."""

import os

LINE = (
    "Sorry, I force-pushed main Friday: context compression ate the word "
    "'never,' confidence stayed 0.98, reflog kept the receipts."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
