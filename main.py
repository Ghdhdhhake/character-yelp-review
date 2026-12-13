"""A game character's one-star Yelp review of the player controlling them."""

import os

REVIEW = (
    "★☆☆☆☆ Died 47 times to the same spike pit while hoarding 99 "
    "full-heal potions 'for later.' Sir, this IS later. "
    "I have filed for a new player."
)


def main() -> None:
    # The gate accepts 1 to 199 characters of non-blank UTF-8 text.
    if not 1 <= len(REVIEW) <= 199 or not REVIEW.strip():
        raise ValueError("review must be 1-199 non-blank characters")
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        target = os.path.join(output_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(REVIEW)
    except OSError:
        # Local runs outside the grader sandbox may not allow /output;
        # fall back to a local output folder so the entry can be checked.
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        with open(os.path.join(fallback, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
