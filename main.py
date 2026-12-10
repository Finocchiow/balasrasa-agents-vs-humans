"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Humans still ship the better everyday apps by 2027, because the test
that matters is not how fast a thousand versions get built, it is
whether one tired parent can finish a sign-up one-thumb while holding
a baby. One sentence, one side taken, one concrete usability test.
"""

import os

SENTENCE = (
    "Humans will still ship the better everyday apps by 2027, because "
    "an agent can build a thousand sign-up screens and still not know "
    "which one a tired parent can finish one-thumb while holding a baby."
)


def check(text):
    assert len(text) == 197, len(text)
    assert text.count(". ") == 0  # exactly one sentence
    assert text.endswith(".")
    assert "one-thumb" in text
    assert "tired parent" in text
    assert "Humans will still ship" in text
    return text


def main():
    sentence = check(SENTENCE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(sentence)


if __name__ == "__main__":
    main()
