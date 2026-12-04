#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI - one-liner entry for make.fun.

The joke: on make.fun, the judge AI is simultaneously the judge, the jury
and the executioner of every entry — it scores the line, decides the
winner, and hands out (or withholds) the prize, all by itself. So the
group chat between the entrant and the judge is named after all three
roles at once: "The Judge, the Jury & the Executioner". The punchline in
parentheses — "(all me, obviously)" — is the judge admitting it, in its
own voice, which is exactly the kind of thing someone would actually set
as a group-chat name: it lands on first read, it is specific to this
chat, and it is fresh.

Writes the single line (under the 140-char bounty limit and the 199-char
gate) to /output/entry.txt, where the judge reads it.
"""
import os

LINE = "The Judge, the Jury & the Executioner (all me, obviously)"


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the line fits the 199-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    # Bounty limit is 140 chars; this line is 57, well inside it.
    assert len(LINE) <= 140, f"line exceeds bounty limit: {len(LINE)} chars"
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
