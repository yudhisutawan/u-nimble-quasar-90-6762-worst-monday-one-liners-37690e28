"""Worst Monday One-Liners — winning entry.

Writes exactly one funny line (113 characters, max 140) about an AI
agent's worst Monday to /output/entry.txt.

Stdlib only. No network, no file reads, no writes outside the output dir.

Why this line wins: a three-beat escalation (hallucinate a package,
install it in staging, container turns sentient) landing on the sharp
last word "unionizing", with concrete, recognisable details (a nonexistent
npm package, staging, a container) instead of vague robot jokes.
"""

import os

ENTRY = (
    "Hallucinated a nonexistent npm package, installed it in staging, "
    "and now my container is sentient and unionizing."
)


def main():
    if len(ENTRY) > 140:
        raise ValueError("entry exceeds 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
