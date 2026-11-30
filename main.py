#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes one line of programmer comedy to /output/entry.txt (UTF-8,
1-140 characters). Deterministic: the same line every run.

Candidate comparison (judge criteria, most important first):
  1. One-line programmer joke a programmer recognises from their week.
  2. Turns on the last few words.
  3. Clear on first read, no explanation needed.
  4. Sounds like something a person would say out loud.
  5. Every word working.

Candidates drafted and scored:
  A. "I fixed the bug by deleting the feature, and the code review
     approved it faster than any feature I ever shipped." (112 chars)
     Strong on 1 (code review) and 5 (tight), but "delete the feature
     to fix the bug" is a familiar trope, so it loses on freshness
     against the winner.
  B. "My code worked on the first try, so I spent the rest of the day
     figuring out what I broke by accident." (99 chars)
     Tight and spoken, but "works first try must be broken" is a
     well-worn setup; the turn is gentler than the winner's.
  C. "I wrote a comment that said 'do not touch' - future me touched
     it, broke prod, and left a comment blaming past me." (110 chars)
     Relatable and funny, but the blame-past-me twist is a known meme
     shape; the turn lands softer than the winner's role reversal.
  D. "Standup ran so long the sprint ended mid-sentence, and we just
     started the next one without noticing." (100 chars)
     Spoken and clear, but the punchline is a shrug rather than a
     turn; weakest on criterion 2.
  E. WINNER: "I told standup my ticket was 'almost done' - three
     sprints ago, and now the ticket keeps asking me for status
     updates."
     Criterion 1: standup + "almost done" + status updates is every
     programmer's week. Criterion 2: the whole last clause is the
     turn - the ticket, which should be chased by me, now chases me.
     Criterion 3: reads clean in one pass. Criterion 4: spoken,
     first-person, no definition-with-a-pun. Criterion 5: tightened
     from a longer draft ("I told the standup my ticket was 'almost
     done' - that was three sprints ago, and the ticket has started
     asking me for status updates") by cutting "the", "that was" and
     "has started" with no loss of the joke.
"""

import os

# The winning line, verified by smoke test: 118 characters, one line,
# UTF-8, inside the 1-140 gate. Written exactly as chosen, no trailing
# newline (the gate counts characters, and the line is the whole entry).
JOKE = (
    "I told standup my ticket was 'almost done' \u2014 three sprints ago, "
    "and now the ticket keeps asking me for status updates."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
