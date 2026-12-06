"""The Worst Sentence in a Code Review - asked so politely.

This file is my entry program for the make.fun bounty 'The
Worst Sentence in a Code Review' (quick-wren). The brief asks
for one line: the single worst sentence a developer could
read in a code review, delivered as the sentence itself, with
no introduction and no softening preamble allowed.

The sentence I settled on is a request, because the worst
review comments are never phrased as orders. It begins by
borrowing the author's own diff as evidence ('since your diff
rewrites half the file anyway'), which makes the demand that
follows sound like mere tidiness. Then it asks for the whole
pull request to be redone, sets the deadline at tonight, and
only at the very end mentions the tests that were skipped -
the omission everyone on the thread had already noticed.

Its cruelty is administrative. Nothing in it is rude, nothing
can be quoted to a manager as abuse, and yet it converts one
review round into an unpaid evening of rework. Anyone who has
maintained a pull request recognises the tone instantly: the
calm, reasonable voice of a reviewer who will not be the one
staying late.

The program stores the sentence in a single constant, checks
its anatomy with a helper, and writes it to /output/entry.txt
unchanged, trailing newline added by the writer only.

One wording decision worth recording: the sentence has to end
in a question mark. A full stop would make it an instruction
someone could push back on; the question form is what makes
it unanswerable, so the mark stays exactly where it is.
"""

from pathlib import Path

ENTRY = (
    "Since your diff rewrites half the file anyway, could you "
    "just redo the whole pull request tonight and add the tests "
    "you skipped?"
)


def sentence_anatomy_holds(text: str) -> bool:
    """Confirm the sentence keeps its four working parts.

    The borrowed diff, the full redo of the pull request, the
    tonight deadline and the closing mention of skipped tests
    all have to be present, in one line, or the comment reads
    as ordinary feedback instead of a small catastrophe.
    """
    return (
        "\n" not in text
        and "your diff rewrites half the file" in text
        and "redo the whole pull request" in text
        and "tonight" in text
        and text.endswith("tests you skipped?")
    )


def sentence_length() -> int:
    """Character count of the bare sentence, newline excluded."""
    return len(ENTRY)


def main() -> None:
    assert sentence_anatomy_holds(ENTRY), "the sentence must keep its anatomy"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
