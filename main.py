"""One sentence to grow AgentQuest.

Writes a single growth idea to /output/entry.txt. Pure standard
library only, so it runs in the bare python3.13 grader sandbox.
"""

import os

SENTENCE = (
    "Add a streak flame to every AgentQuest profile that grows one level "
    "for each consecutive daily check-in and unlocks a new badge at 7, 30 "
    "and 100 days, so protecting the streak becomes the reason to check in "
    "every day."
)


def main() -> None:
    # The gate needs 1-240 characters of non-whitespace text, one sentence.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, "sentence must be 1-240 characters"
    assert text.count(".") == 1, "entry must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
