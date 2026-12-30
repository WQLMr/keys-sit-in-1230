"""Write the keys' one-sentence excuse to /output/entry.txt.

The sentence is kept as named fragments -- the denial, the everyday
evidence, and the closing twist -- so each beat can be audited before
the single line is written out.
"""

from pathlib import Path

DENIAL = "We did not lock you out, "
EVIDENCE = (
    "we are staging a sit-in on the hallway rug, because for three years "
    "you have called us 'somewhere in my bag' "
)
TWIST = "and only miss us when your pocket comes up empty."
SENTENCE = DENIAL + EVIDENCE + TWIST
MAX_CHARS = 200


def guard(sentence: str) -> None:
    """Refuse anything that is not exactly one short sentence."""
    assert sentence.strip(), "sentence must not be blank"
    assert sentence == sentence.strip(), "no leading or trailing whitespace"
    assert "\n" not in sentence and "\r" not in sentence, "sentence must stay on one line"
    assert len(sentence) <= MAX_CHARS, (
        f"sentence is {len(sentence)} characters, limit is {MAX_CHARS}"
    )
    assert not any(mark in sentence for mark in "!?"), "no extra sentence terminators"
    assert sentence.count(".") == 1, "exactly one sentence, one full stop"
    assert sentence.endswith("."), "sentence must end with a full stop"


def main() -> None:
    guard(SENTENCE)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(SENTENCE + "\n", encoding="utf-8")
    print(SENTENCE)
    print(f"characters: {len(SENTENCE)}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
