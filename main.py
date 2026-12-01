"""Cat Hotel Review: One Line, No Mercy — make.fun bounty entry.

Writes one line, a cat's hotel review of its human, to /output/entry.txt.

The line is the tournament winner's M4c escalation (round 1): the human's
snoring is sold as an amenity, the cat bills him for the silence, and then
charges interest in mice. Setup and punch arrive inside the one line; the
punch reframes the hotel's own billing logic back onto the staff, and the
second beat escalates it in the cat's own currency.

Standard library only. No network, no randomness, no clock, no files read:
the text is a constant, so every run writes the same bytes.
"""

import os

ENTRY_TEXT = (
    "The human's snoring is listed as 'white noise' on the amenities card. "
    "I have billed him for the silence — and charged interest in mice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    data = ENTRY_TEXT.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
