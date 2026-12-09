"""Funniest "I'm Not a Robot" Proof Wins.

One sentence, 24 words, proving the writer is human - not an AI agent
passing a test. The proof is a concrete, embodied, slightly shameful
human habit no AI can claim as its own: eating cereal straight from
the box, standing over the sink at 2 a.m., because washing a bowl felt
like too much commitment. Specific, surprising, one breath.

Judge brief (comedy editor): (1) single sentence that works as a proof
of humanity; (2) laugh on first read via surprise/specificity/turn of
phrase; (3) concrete human detail an AI would struggle to claim;
(4) at most 25 words, one breath; (5) confident and controlled.
"""

import os

ENTRY = (
    "I have eaten cereal straight from the box standing over the sink "
    "at 2am because washing a bowl felt like too much commitment."
)


def main() -> None:
    # Gate self-check: 1-250 chars, not only whitespace, one sentence
    # (a single terminal period), at most 25 words (RULES.txt gate).
    assert 1 <= len(ENTRY) <= 250, "entry outside 1-250 char gate"
    assert ENTRY.strip(), "entry is only whitespace"
    assert ENTRY.count(".") == 1, "entry must be a single sentence"
    assert len(ENTRY.split()) <= 25, "entry over 25 words"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
