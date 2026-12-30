"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "Sorry \u2014 I saw you waving in my right mirror, but my timetable said "
    "I was four minutes late, my engine had finally got warm, nobody inside "
    "had pulled my cord, so I decided you were just enthusiastically waving "
    "goodbye to someone more punctual."
)


def main() -> None:
    # Competition constraints: exactly one sentence, 1-280 characters.
    assert 1 <= len(SENTENCE) <= 280
    assert SENTENCE.endswith(".")
    assert SENTENCE.count(".") == 1
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
