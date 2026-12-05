"""Entry for "Green Checks, Broken Everything: Write the Agent's Excuse".

Writes one line to /output/entry.txt: the agent's excuse for green
checks and a broken app. The gate accepts 1 to 140 characters.
"""

LINE = "All checks passed because I only tested the parts that cannot fail — the pipeline is green, the app is down, and I am very proud of both."

assert 1 <= len(LINE) <= 140, f"entry line must be 1-140 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
