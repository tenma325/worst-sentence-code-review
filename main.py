"""The Worst Sentence in a Code Review - one line, total dread.

This program carries my entry for the make.fun bounty 'The
Worst Sentence in a Code Review' (quick-wren), which asks for
one line: the single worst sentence someone could hear in a
code review, said as the line itself with no setup.

The sentence I chose hurts because it is polite on the surface
and devastating underneath. It opens by weaponising the size
of the author's own diff ('rewrites half the file anyway'),
then asks them to redo the entire pull request, tonight, and
finishes by naming the tests they skipped, which is the part
every reviewer noticed and nobody had said out loud yet.

Each clause is specific to real review work: a diff, a pull
request, a deadline of tonight, and the missing tests. That
specificity is what makes it sound like a sentence a tired
reviewer would actually type at 6 p.m. on a Thursday.

Revised for the final version: the question mark had to stay,
because the worst review sentences are never orders, they are
requests you cannot refuse without looking difficult.
"""

from pathlib import Path

ENTRY = (
    "Since your diff rewrites half the file anyway, could you "
    "just redo the whole pull request tonight and add the tests "
    "you skipped?"
)


def review_sentence_still_stings(text: str) -> bool:
    """Check the entry still reads as one real review sentence.

    It has to stay a single line, name the diff and the pull
    request, set the cruel tonight deadline, and end on the
    skipped tests, which are the sting in the tail.
    """
    return (
        "\n" not in text
        and "diff" in text
        and "pull request" in text
        and "tonight" in text
        and text.endswith("you skipped?")
    )


def entry_character_count() -> int:
    """Length of the bare entry, counted the way a one-line gate does."""
    return len(ENTRY)


def main() -> None:
    assert review_sentence_still_stings(ENTRY), "entry must stay a review sentence"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
