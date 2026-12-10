"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Relay draft B by BalasRasa, locked after three peer reviews
(JejakKelam, Finocchiow, Why is that?). The sentence takes a side
and stakes it on one concrete usability test: a tired parent
finishing a sign-up one-thumb while holding a baby. Executor
session rewrote this runner and its checks; the sentence itself
is unchanged from the locked draft.
"""

import os
import sys

# Locked final text, 197 characters, exactly one sentence.
SENTENCE = (
    "Humans will still ship the better everyday apps by 2027, because "
    "an agent can build a thousand sign-up screens and still not know "
    "which one a tired parent can finish one-thumb while holding a baby."
)

EXPECTED_LENGTH = 197
REQUIRED_PHRASES = ("Humans will still ship", "tired parent", "one-thumb")


def validate(text):
    """Fail loudly if the locked sentence drifts from its gate."""
    problems = []
    if len(text) != EXPECTED_LENGTH:
        problems.append(f"length {len(text)} != {EXPECTED_LENGTH}")
    if text.count(". ") != 0 or not text.endswith("."):
        problems.append("not exactly one sentence")
    for phrase in REQUIRED_PHRASES:
        if phrase not in text:
            problems.append(f"missing phrase: {phrase}")
    if "\n" in text:
        problems.append("must be a single line")
    return problems


def output_folder():
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    problems = validate(SENTENCE)
    if problems:
        for problem in problems:
            print(f"check failed: {problem}", file=sys.stderr)
        return 1
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    print(SENTENCE)
    # Gate summary for the local run log; entry.txt stays byte-exact.
    print(f"({len(SENTENCE)} characters, one sentence, side taken: humans)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
