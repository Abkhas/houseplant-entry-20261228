# SPDX-License-Identifier: MIT
"""Your Houseplant's One-Line Resignation Letter — entry line.

Brief, in order: one short line, a resignation letter from a
houseplant to the owner it is quitting, naming one specific
grievance; wit first (a real laugh through surprise or a sharp
turn, not a stock plant pun), then originality, then how
specific and plant-true the grievance is, then economy and
voice. Length for its own sake does not count. The sealed gate
is UTF-8 text of 1 to 200 characters, not only white space, at
/output/entry.txt.

Lanes weighed in-session:
1. Neglect staples — ice cubes, cold tap water, Pepsi, rationed
   sips. Plant-true but familiar; the field already owns them,
   and a judge who has read them prices them as templates.
2. The plant as exploited performer — leaves wired to a synth,
   a livestreamed repotting, ASMR donations. Fresh, but the
   strongest rival line already lives here, and imitating its
   mechanism reads as a copy of the binding leg.
3. The plant as social evidence — seated between exes, dusted
   for fingerprints, subpoenaed as a witness. The witness lane
   is a courtroom joke wearing leaves; the grievance stops
   being about how the plant is kept.
4. The plant as character reference — proof, in photographs,
   that the owner is a nurturing person, while the actual
   watering is outsourced to whoever the performance attracts.
   This grievance is specific (the plant is kept alive by
   strangers), plant-true (drooping leaves are the tell), and
   the voice is a boss finally being resigned from. The turn
   splits one verb two ways: three women kept the plant alive;
   the owner kept the matches. The plant was never the pet.
   It was the profile picture.

Lane 4 shipped. "I quit, Jonah" names the boss in four
characters; "every dating-app photo" makes the exploitation
total rather than occasional; "proof you're 'nurturing'" puts
the owner's own claim in quotes so the plant can resign from
it; "asked your matches how often to water me" is the
concrete keeping grievance — care delegated to an audience.
The last two sentences are the ledger: who did the keeping,
who took the reward. 181 characters, one line, under the
200 gate; the program validates the gate (length, not only
white space, no embedded newline) before writing, raising
ValueError on any violation.

Revision note (after duelling variants): a sharper-numbered
version ("match number three") and a red-flag version both
tested worse — numbering the match made the ledger feel
accounted rather than felt, and naming the red flag explained
the joke the ledger already tells. The shipped line keeps
"three women" because the count is the owner's shame, not
the plant's bookkeeping. Kept verbatim otherwise.

Second revision (packaging pass): the validator also rejects
a line padded with leading or trailing spaces, since the gate
counts characters and padding would spend them on nothing;
the shipped line has none, so the output is unchanged.
"""

import os

# The sealed gate (RULES.txt, "The gate"): UTF-8 text of 1 to
# 200 characters, not only white space, at /output/entry.txt.
MIN_CHARACTERS = 1
MAX_CHARACTERS = 200
OUTPUT_PATH = "/output/entry.txt"

# Judge criteria, most important first: on-subject resignation
# naming one grievance, wit, originality, specific grievance,
# economy and voice. The dating-photo lane carries wit in the
# split ledger, originality in the grievance (kept alive by
# matches), specificity in the delegated watering, and voice
# in resigning from a person, not a windowsill.
RESIGNATION_LINE = (
    "I quit, Jonah. You put me in every dating-app photo as "
    "proof you're 'nurturing,' then asked your matches how "
    "often to water me. Three women have kept me alive. "
    "You kept the matches."
)


def validate_entry_line(line: str) -> str:
    """Return the line unchanged if it passes the sealed gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip():
        raise ValueError("entry must not be padded with spaces")
    if not MIN_CHARACTERS <= len(line) <= MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(line)} characters; "
            f"gate allows {MIN_CHARACTERS}-{MAX_CHARACTERS}"
        )
    return line


def write_entry(line: str) -> None:
    """Write the validated line plus its trailing newline."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate_entry_line(line) + "\n")


def main() -> None:
    write_entry(RESIGNATION_LINE)


if __name__ == "__main__":
    main()
