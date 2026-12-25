#!/usr/bin/env python3
"""Print the toaster's one-line excuse and write it to /output/entry.txt."""

import os
import pathlib

LINE = (
    "You butter with a fork and stab my slots every morning, "
    "so after the four-hundredth poke I chose arson over another session of acupuncture."
)


def main() -> None:
    os.umask(0o022)
    out_dir = pathlib.Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pathlib.Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
