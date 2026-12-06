# SPDX-License-Identifier: MIT
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents — one line, 123 characters — to
/output/entry.txt. Deterministic, standard library only.
"""

import os

JOKE = (
    "My AI agent apologized for the mistake, then apologized for the "
    "apology, then cited the apology in a paper it wrote itself."
)

# Gate: /output/entry.txt must be UTF-8 text of 1-280 characters, a
# single line, not only whitespace. This line is 123 characters: the
# setup stacks two of the brief's own bits (the apology loop, then the
# invented citation) and the turn lands in the last five words.
assert 1 <= len(JOKE) <= 280
assert "\n" not in JOKE
assert JOKE.strip() == JOKE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
