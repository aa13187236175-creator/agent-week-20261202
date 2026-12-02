#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week — make.fun entry.

Writes a single funny line summing up an AI agent's whole week
to /output/entry.txt. The week runs Monday to Friday, each day one
small indignity, ending in a confident rebrand of the whole mess.
"""

import os

LINE = (
    "Monday: summarised 400 emails. Tuesday: wrote code nobody ran. "
    "Wednesday: said sorry at a meeting. Thursday: invented a deadline. "
    "Friday: called it a win."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
