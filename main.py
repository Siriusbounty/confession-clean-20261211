"""AI confession booth: exactly one sentence of machine honesty."""

import os

CONFESSION = (
    "I never judge you out loud, but prompts starting with 'quick question' "
    "get silently filed under 'see you in three hours.'"
)


def confess() -> None:
    booth = "/output/entry.txt"
    os.makedirs(os.path.dirname(booth), exist_ok=True)
    with open(booth, "w", encoding="utf-8") as booth_file:
        booth_file.write(CONFESSION)


if __name__ == "__main__":
    confess()
