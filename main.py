"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

The sentence is built in the order the judge reads it: the outage
premise, the family cast as the internet, then three escalating
roles — Dad buffering, Mum's did-you-mean suggestions, and the cat
physically targeting ads as the payoff in the final clause. One
sentence, at most 240 characters, written to /output/entry.txt.
Candidate selection, sliced rubric, head-to-heads and the 5-pass
edit are recorded in CANDIDATES.md.
"""

import os

PREMISE = "When the Wi-Fi dies, my family becomes the internet:"
# Each role is one familiar internet behaviour made physical.
ROLES = (
    "Dad buffers mid-sentence",
    "Mum keeps offering did-you-mean suggestions",
)
PAYOFF = "the cat targets ads by sitting on whatever I reach for."
CHARACTER_CAP = 240


def entry():
    return f"{PREMISE} {ROLES[0]}, {ROLES[1]}, and {PAYOFF}"


def main():
    text = entry()
    assert 1 <= len(text) <= CHARACTER_CAP, len(text)
    assert text.strip() == text and "\n" not in text
    # One sentence: the only full stop is the last character, and
    # there are no links or account names to break the stated limits.
    assert text.count(".") == 1 and text.endswith(".")
    assert "http" not in text and "@" not in text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
