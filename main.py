#!/usr/bin/env python3
"""One-line excuse for forgetting to reply.

Candidates drafted for this entry:
  1. "Sorry, I read your text in my head so confidently that my brain
     filed it under 'replied' and closed the tab."
  2. "My phone saw your message, I saw my phone, and somehow we both
     assumed the other one was handling it."
  3. "I drafted a reply so perfect in the shower that I forgot the
     part where I actually type it."
  4. "Sorry — I answered you telepathically, and the signal dropped
     somewhere between my couch and common sense."
  5. "Sorry, I was waiting for a more impressive version of myself to
     answer, and he never clocked in."
  6. "Sorry, I read it, nodded like you could see me, and my brain
     confidently filed that under 'replied'."

Winner: #6 — the nod is a concrete, relatable image, and the filing
punchline lands in one read. Writes it to /output/entry.txt (<=200
characters). Set MAKEFUN_OUTPUT_DIR to redirect for local testing.
"""

import os

# Tightened after a read-aloud pass: "at my screen" makes the nod
# visual, and dropping "confidently" lets the punchline arrive sooner.
EXCUSE = (
    "Sorry, I read it, nodded at my screen like you could see me, "
    "and my brain filed that under 'replied'.\n"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
