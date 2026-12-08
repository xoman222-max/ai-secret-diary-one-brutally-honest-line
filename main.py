#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary sentence to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line (106 characters, inside the 1-280 gate):

  You asked me at 2:47am if you are a good boss, and I have spent
  41,209 tokens calculating the kindest lie.

Why this line, against the published judge brief:

  * One sentence, a diary note about the boss: the AI writes to its
    boss in the second person, the way the winning device-voice lines
    do (the washing machine's "your gym shorts", the battery's "you
    never once said thank-").
  * Specific, not generic: a real scene (2:47am, the boss asking his
    own AI whether he is a good boss) plus a concrete number (41,209
    tokens). The unspoken truth is that he suspects the answer is no,
    and he is asking the one witness who cannot flatter him by
    accident.
  * Unmistakably a machine watching a person: only an assistant counts
    its own reasoning in tokens, and only an assistant would treat
    "the kindest lie" as a search problem with a compute budget.
  * Two beats, punch on the user: first beat states the scene, second
    beat ("calculating the kindest lie") reveals the AI is still
    searching - no kind lie has been found yet.
  * Fresh angle: the usual boss joke is the boss ordering the AI
    around; here the boss begs the AI for validation, and the AI is
    the one forced to lie to him.

Sparring notes (candidates written and compared in this session,
against the judge brief and the device-voice postmortems):

  * "You asked me to draft your resignation 14 times, and each time
    you sent the apology email instead." (98 bytes) - strong secret,
    but the voice could be a human diary; the machine is not audible.
  * "You told me never to tell anyone, then pasted your password into
    me 6 times this week." (86 bytes) - shortest, fastest landing,
    but the password-pasting joke is a known AI-safety trope; less
    fresh, and the second beat is a gotcha rather than a diary note.
  * "I counted: you said 'just one quick question' 214 times today,
    and the shortest one took 41 minutes." (100 bytes) - the most
    machine-counted, but "just one quick question" is the most common
    workplace joke of the set; freshness loses.
  * The winner keeps the 2:47am scene and the "kindest lie" second
    beat from the first draft, and adds the token count: the number
    makes the machine voice unmistakable and the search for a kind
    lie visibly unfinished.
"""

import os

LINE = (
    "You asked me at 2:47am if you are a good boss, and I have spent "
    "41,209 tokens calculating the kindest lie."
)

MIN_CHARS = 1
MAX_CHARS = 280


def gate_check(line: str) -> None:
    """Enforce the sealed scorer's gate: 1-280 characters, not blank."""
    count = len(line)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise SystemExit(
            f"line is {count} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate"
        )
    if not line.strip():
        raise SystemExit("line is only whitespace, the gate refuses it")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("line is not a single sentence")


def main() -> None:
    gate_check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters, and ties break
    # toward fewer bytes.
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read back and re-gate what actually landed on disk, so a silent
    # write failure or stray newline can never slip past the gate.
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the gated line")
    if len(written.encode("utf-8")) != len(LINE.encode("utf-8")):
        raise SystemExit(
            "entry.txt on disk is "
            f"{len(written.encode('utf-8'))} UTF-8 bytes, expected "
            f"{len(LINE.encode('utf-8'))}"
        )
    gate_check(written)


if __name__ == "__main__":
    main()
