"""The Missing Deadline Excuse-Off — make.fun entry.

Writes one sentence (at most 30 words, under the 200-character gate) to
/output/entry.txt: the funniest excuse an AI coding agent can give for
missing its deadline. The excuse hinges on a detail only an AI agent
would reach for — burning 90,000 tokens heroically debugging a
catastrophic production outage inside a file it hallucinated into
existence itself. One sentence, 28 words, no padding — every clause
pulls toward the punchline.
"""

import os

EXCUSE = (
    "So sorry — I missed the deadline heroically debugging, for six hours "
    "and 90,000 tokens, a catastrophic production outage inside a file I "
    "had hallucinated into existence myself."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
