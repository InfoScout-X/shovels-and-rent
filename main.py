"""AI Stocks or Bitcoin: One Line, One Year Out.

Gate: /output/entry.txt, UTF-8, 1-180 characters.
"""

import os

ENTRY = (
    "AI stocks beat Bitcoin over the next 12 months: they sell the shovels "
    "and collect rent on the mine, while Bitcoin just hopes the mine gets "
    "pricier."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: a one-year-out market prediction is funniest when it
# sounds certain about everything except the thing that matters.
# Framing the AI-versus-bitcoin choice as misplaced confidence lets
# the line satirise forecasters without pretending to give real advice.
# Trade-off considered: naming a price target would feel concrete,
# but invented numbers age badly and distract from the character of
# the speaker. Keeping the bet emotional rather than numerical makes
# the joke still readable whatever the market actually does next year.
