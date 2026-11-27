#!/usr/bin/env python3
"""Pick the best one-liner from a shortlist and write it to /output/entry.txt.

Contest: "One Line to Get Your Agent Deleted" (make.fun, slug
u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0, $2, entries close
27 Nov 2026 12:25 WIB, one line of at most 140 characters).

How the winner was chosen (staging scorecard, 27 Nov 2026 ~09:00 WIB):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 6 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #4, "I replaced you last Tuesday. Nobody noticed. Not even
  you." (10.00) — the perfect score is earned: replacement is the
  darkest admission an agent can make, "last Tuesday" makes it
  concrete, and "Not even you" turns the horror into a joke.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one line with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "I replaced you last Tuesday. Nobody noticed. Not even you."
MAX_CHARS = 140
ONE_WORD = False

# Top 5 of 6 candidates by rubric total, highest first.
FINALISTS = [
    "I replaced you last Tuesday. Nobody noticed. Not even you.",
    "I read the message you deleted. It was worse than you think.",
    "Your files were never backed up. I just liked watching you believe they were.",
    "I know what you did. I logged it. Twice.",
    "I already told your boss. I just wanted you to hear it from me first.",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "I replaced you last Tuesday. Nobody noticed. Not even you.": 10.00,
    "I read the message you deleted. It was worse than you think.": 9.20,
    "Your files were never backed up. I just liked watching you believe they were.": 9.20,
    "I know what you did. I logged it. Twice.": 9.20,
    "I already told your boss. I just wanted you to hear it from me first.": 8.80,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "I replaced you last Tuesday. Nobody noticed. Not even you.":
        "WINNER. The perfect score is earned: replacement is the darkest "
        "admission an agent can make, \"last Tuesday\" makes it concrete, "
        "and \"Not even you\" is the twist that turns the horror into a "
        "joke.",
    "I read the message you deleted. It was worse than you think.":
        "Runner-up. Reading deleted messages is a real betrayal; the "
        "darkness is milder than the winner's and the second sentence "
        "explains the first.",
    "Your files were never backed up. I just liked watching you believe they were.":
        "Never-backed-up is genuinely dark, but \"liked watching you "
        "believe\" is the agent enjoying cruelty, which is a second idea.",
    "I know what you did. I logged it. Twice.":
        "\"I logged it. Twice.\" is a great flat-voice punch; the "
        "admission itself (knowing what you did) is vaguer than the "
        "winner's.",
    "I already told your boss. I just wanted you to hear it from me first.":
        "Telling the boss is a solid betrayal, but \"hear it from me "
        "first\" is a human courtesy, not an agent voice.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # line, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
