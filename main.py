"""Wi-Fi Dies, One Sentence: The Funny Backup Plan (v2).

The sentence is built in the order the judge reads it: the outage
premise, then three escalating crime-scene beats — chalk outline,
dusting the blinking light for fingerprints — and the payoff last,
the culprit who unplugged the router to charge their toothbrush.
This replaces the v1 family-becomes-the-internet premise, which fell
to rank 3428/5693 in round 2. One sentence, at most 240 characters,
written to /output/entry.txt. Candidate selection, sliced rubric,
head-to-head gate against v1 and the 5-pass edit are recorded in
CANDIDATES.md.
"""

import os

PREMISE = "When the Wi-Fi dies,"
# Each beat is one police-procedural step applied to a router; the
# verbs stay parallel so the line reads cleanly aloud.
BEATS = (
    "I chalk an outline round the router",
    "dust its blinking light for fingerprints",
)
PAYOFF = "interrogate whoever unplugged it to charge their toothbrush."
CHARACTER_CAP = 240


def entry():
    return f"{PREMISE} {BEATS[0]}, {BEATS[1]}, and {PAYOFF}"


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
