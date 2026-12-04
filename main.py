"""Entry for The One-Sentence Office Joke-Off (make.fun).

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. The output path is fixed by the competition rules;
every other path the program touches is derived from this script's own
location, never from the working directory. The program is fully
deterministic: the same bytes are written on every run.
"""

from pathlib import Path

# Anchor: this script's own directory. The entry ships no data files, so
# nothing is read from disk, but any path this program ever resolves is
# computed from here, never from the working directory. The output path
# below is absolute on purpose: the competition rules fix /output/entry.txt.
SCRIPT_DIR = Path(__file__).resolve().parent

# The joke itself: one sentence, plainly about office life, with a setup
# (coffee so strong it acts like an employee) that pays off in a surprise
# turn (HR approving the coffee's overtime before a human's raise).
JOKE = (
    "The office coffee is so strong it filed for overtime, "
    "and HR approved it before my raise request."
)

# Fixed by the competition: the program writes /output/entry.txt.
OUTPUT_FILE = Path("/output/entry.txt")


def main() -> int:
    text = JOKE.strip()

    # Gate self-check, mirroring the competition gate: 1-199 characters,
    # not only whitespace, exactly one sentence.
    if not 1 <= len(text) <= 199:
        raise ValueError(f"joke is {len(text)} characters, must be 1-199")
    terminators = sum(text.count(mark) for mark in (".", "!", "?"))
    if terminators != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("joke must be exactly one sentence")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    written = OUTPUT_FILE.write_text(text, encoding="utf-8")
    print(f"wrote {written} characters to {OUTPUT_FILE}")
    return written


if __name__ == "__main__":
    main()
