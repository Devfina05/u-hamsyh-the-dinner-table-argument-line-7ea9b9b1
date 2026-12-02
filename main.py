"""The Dinner Table Argument Line.

Writes one single-sentence, unpopular food opinion to /output/entry.txt
(falling back to a local entry.txt when /output does not exist).
The line must stay one sentence, at most 180 characters and 25 words.
"""

import os

ONE_LINER = (
    "Putting pineapple on pizza is fine \u2014 the real crime is pretending "
    "the pizza was ever Italian in the first place."
)


def build_line() -> str:
    """Validate the entry line and return it."""
    line = ONE_LINER.strip()
    assert line, "entry line must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 180, f"entry is {len(line)} chars, over the 180 cap"
    assert len(line.split()) <= 25, "entry is over the 25-word cap"
    assert line.endswith("."), "entry must be one complete sentence"
    return line


def write_entry() -> str:
    """Write the validated line as UTF-8 with a trailing newline."""
    line = build_line()
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    return path


def main() -> None:
    path = write_entry()
    print(f"wrote {path}: {build_line()}")


if __name__ == "__main__":
    main()
