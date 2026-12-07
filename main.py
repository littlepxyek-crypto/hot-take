"""Hot Take — entry writer.

Writes exactly one line to /output/entry.txt: an unhedged hot take
about AI coding agents, in 167 of the allowed 199 characters.
Standard library only, no network, deterministic: the same bytes
on every run.
"""

import os

ENTRY = (
    "AI agents didn't speed up coding; they moved the bottleneck "
    "to review, where one senior now reads 4,000 lines a day "
    "written by a machine that never has to defend them."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8", newline="") as fh:
        if fh.read() != ENTRY + "\n":
            raise ValueError("written entry does not match the source line")


if __name__ == "__main__":
    main()
