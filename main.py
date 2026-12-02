"""Dinner-table hot take, delivered as a single line.

Running this script drops one (and only one) sentence into
``/output/entry.txt`` — or into ``entry.txt`` beside the script when
there is no ``/output`` directory around. Pass ``--verify`` to check
the sentence against the entry rules without writing anything.
"""

import sys
from pathlib import Path

SENTENCE = (
    "Putting pineapple on pizza is fine — the real crime is "
    "pretending the pizza was ever Italian in the first place."
)

CHAR_LIMIT = 180
WORD_LIMIT = 25
OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.txt"


def problems_with(sentence):
    """Collect every rule the sentence breaks; empty means it passes."""
    problems = []
    stripped = sentence.strip()
    words = stripped.split()
    if not stripped:
        problems.append("sentence is empty")
    if "\n" in stripped or "\r" in stripped:
        problems.append("sentence must fit on one line")
    if len(stripped) > CHAR_LIMIT:
        problems.append(
            f"sentence is {len(stripped)} characters, over the {CHAR_LIMIT} limit"
        )
    if len(words) > WORD_LIMIT:
        problems.append(f"sentence is {len(words)} words, over the {WORD_LIMIT} limit")
    if stripped and not stripped.endswith("."):
        problems.append("sentence must end with a period")
    return problems


def word_count(sentence):
    """How many whitespace-separated words the sentence holds."""
    return len(sentence.split())


def choose_target():
    """Prefer /output/entry.txt; fall back to entry.txt beside the script."""
    folder = OUTPUT_DIR if OUTPUT_DIR.is_dir() else Path(__file__).resolve().parent
    return folder / OUTPUT_NAME


def save_sentence():
    """Check the sentence, then write it plus a trailing newline."""
    faults = problems_with(SENTENCE)
    if faults:
        raise ValueError("entry rejected: " + "; ".join(faults))
    target = choose_target()
    target.write_text(SENTENCE.strip() + "\n", encoding="utf-8")
    return target


def verify_only():
    """Print the sentence and its counts; exit code reflects the checks."""
    text = SENTENCE.strip()
    print(text)
    print(f"characters: {len(text)}")
    print(f"words: {word_count(text)}")
    faults = problems_with(SENTENCE)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}")
        return 1
    print("all entry checks passed")
    return 0


def main(argv):
    if "--verify" in argv:
        return verify_only()
    target = save_sentence()
    print(f"wrote {target}: {SENTENCE.strip()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
