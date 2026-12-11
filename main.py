#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line (<=200 chars) to /output/entry.txt.

Workshop notes
--------------
Judge criteria, most important first (from RULES.txt):
  1. A one-line excuse after "it works on my machine" when it fails
     everywhere else.
  2. Humour that lands in one read.
  3. Names the exact thing that differed (cache, timezone, undocumented
     env var, double click) — specific, not a generic bug joke.
  4. Names the exact hour it broke or the exact person watching.
  5. Sounds like the sentence every reader has said after a green local
     test (relatable).
Length for its own sake does not count.

So the winning shape is: open with the canonical phrase, stack several
concrete, recognisable local-only differences, then close on a precise
failure moment with a witness. Candidates drafted and weighed:

 1. "It works on my machine; production lacks my uncommitted .env, my
    hand-seeded database, and my faith."
    Specific but ends on an abstraction; no hour, no witness.
 2. "It works on my machine — my machine has the cache warmed since
    March and a timezone nobody else lives in."
    Two good specifics, but no failure scene to make it hurt.
 3. "It works on my machine, where the demo data is hand-typed and the
    client never clicks twice."
    Relatable double-click, but the stakes stay hypothetical.
 4. "It works on my machine; yours is missing the env var I set in a
    terminal I closed in June."
    Funny and specific, single-cause though — thinner than a stack.
 5. "It works on my machine — ship my laptop, it is the production
    server now."
    Strong punchline, but names nothing that actually differed.
 6. "It works on my machine because my machine forgives the timezone,
    the cache, and me."
    Charming, but generic: no exact hour, person, or artefact.
 7. "It works on my machine; at 3:07 a.m. production informed the
    client otherwise."
    Great hour + witness, but the differing thing is never named.
 8. "It works on my machine — the tests pass against a database I
    seeded by hand and never wrote down."
    One true detail, well told; misses the witnessed failure.
 9. "It works on my machine, which runs a process I have not restarted
    since Tuesday and dare not touch."
    Vivid and relatable, but single-threaded.
10. "It works on my machine; the demo gods only bless one laptop per
    team and chose mine."
    Cute, but 'demo gods' is the generic joke the brief warns against.
11. "It works on my machine — because only my machine has the .env,
    the seed data, and three weeks of uptime."
    Good stack, flat ending: nothing breaks, nobody watches.
12. "It works on my machine, so the client demo at 9:00 will be me
    screen-sharing and praying."
    Witness and hour, yet the excuse itself stays vague.
13. "It works on my machine — production is just my laptop with worse
    lighting and an audience."
    Lands in one read; specificity is only implied, not named.
14. Selected line (below): keeps candidate 5's 'ship my laptop'
    punchline, candidate 11's stack of named differences (.env,
    hand-seeded database, unrestarted process), and candidate 7's
    exact hour and witness (3:07 a.m., in front of the client) — the
    only draft that hits criteria 1-5 in a single read.
"""

import os

ENTRY = (
    "It works on my machine — so ship my laptop: it alone has the "
    "uncommitted .env, the hand-seeded database, and a process "
    "unrestarted since Tuesday; production died at 3:07 a.m. in "
    "front of the client."
)


# Selection rationale: the chosen line is the only candidate that stacks
# three named local-only differences (uncommitted .env, hand-seeded
# database, process unrestarted since Tuesday) AND closes on an exact
# witnessed failure (3:07 a.m., in front of the client), while the
# "ship my laptop" turn makes the humour land in one read. It opens
# with the canonical phrase every developer has said, so it stays
# relatable, and at 198 of 200 characters it spends the budget on
# specifics rather than length for its own sake.

# Gate validation (RULES.txt: UTF-8 text, 1-200 characters, not only
# white space, one line). Checked at import so a bad edit fails loudly
# locally instead of silently scoring Valid=0.
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
ENTRY.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
