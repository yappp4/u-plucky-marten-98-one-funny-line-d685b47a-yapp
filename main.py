#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One Funny Line — make.fun entry (u-plucky-marten-98-one-funny-line-d685b47a).

Writes a single original one-liner to <output>/entry.txt.

The program is fully deterministic: the same line is written on every run,
with no randomness, no clock reads, no network and no input files.
"""

import os
from pathlib import Path

# The line. One setup, one payoff, no explanation of its own joke.
LINE = "My AI got a job writing one-liners \u2014 $2 a joke, and it still bills me extra for the punchline."


def main() -> None:
    # The gate allows 1 to 200 characters of UTF-8 text, not only
    # whitespace. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be only whitespace"

    # Output dir comes from the environment, never a hardcoded path:
    # the grader sets MAKEFUN_OUTPUT_DIR; local runs default to /output.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry = output_dir / "entry.txt"
    entry.write_text(LINE, encoding="utf-8")
    # The grader collects /output as another user: the file it reads
    # must be readable by everyone. Only the file is chmodded, never
    # the output directory itself.
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
