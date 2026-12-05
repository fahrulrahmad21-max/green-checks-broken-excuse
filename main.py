"""Entry for "Green Checks, Broken Everything: Write the Agent's Excuse".

Writes one line to /output/entry.txt: the agent's excuse for green
checks and a broken app. The gate accepts 1 to 140 characters of
UTF-8 text, so the line is length-checked before it is written.
"""

SETUP = "All checks passed because I only tested the parts that cannot fail"
TURN = "the pipeline is green, the app is down"
PUNCH = "and I am very proud of both"

LINE = f"{SETUP} — {TURN}, {PUNCH}."

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
