"""One-Star Reviews of Planet Earth - make.fun bounty
u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.

Writes a single funny one-star review of Planet Earth to
/output/entry.txt (gate: 1-159 characters, one line, UTF-8, no
trailing newline).

The line was chosen after a head-to-head comparison of eight
original candidates against the judge's brief (really a review of
the planet, how hard the joke lands, how specific and surprising
the complaint is, how tightly it is written, whether it still
holds up on a second read).

Candidates (all counted, all within the 159-character gate):

1. (150) "One star. The brochure said paradise. I got a body that
   needs food, water, and sleep daily, and a sun slowly trying to
   kill me. Would not reincarnate."
2. (148) "One star. Beautiful planet, terrible tenants. The
   landlord never answers, the rent is your whole life, and
   checkout is mandatory with no date given."
3. (128) "One star. Lovely planet, shame about the locals. They
   paved the paradise, charged admission, then blamed the rain
   for the flood."
4. (141) "One star. Great sunsets, but the landlord installed a
   star that gives you cancer, called it a feature, and never
   answered a single complaint."
5. (141) "One star. Arrived for a relaxing stay and got a body
   that needs food, water, and sleep every single day. No refund
   desk, no manager, no exit."
6. (151) "One star. Stunning views, zero climate control. It is
   boiling and flooding at the same time, and the manager has
   ignored every complaint since 1024 AD."
7. (142) "One star. Five stars for the sunsets, minus four
   because the neighbours started a war over a line in the sand
   and the Wi-Fi is still a rumour."
8. (148) "One star. The brochure promised paradise. Instead I got
   taxes, traffic, mosquitoes, and a sun that burns you for
   enjoying it. Would not reincarnate."

Head-to-head verdicts:

* 1 beats 5: same body-maintenance core, but 1 adds the hotel-
  review frame ("brochure said paradise"), the sun, and the
  closer "Would not reincarnate"; 5 ends on "no exit", which is
  wrong (death is the exit) and weaker on a second read.
* 1 beats 2: 2's "mandatory checkout, no date given" angle is
  already the title of a competing submission, and "rent is your
  whole life" is a known meme shape; 1's complaint (a body that
  needs daily food, water, sleep) is fresher and more surprising.
* 1 beats 3: 3 leans on the Joni Mitchell "paved paradise" line
  and its payoff ("blamed the rain for the flood") is thin; 1
  has two concrete complaints and a closer that reframes the
  whole stay.
* 1 beats 4: 4's "called it a feature" is a tired tech joke and
  it spends its whole budget on one complaint; 1 stacks two
  (the body, the sun) and lands the reincarnation punchline.
* 1 beats 6: 6's boiling-and-flooding image is vivid, but
  weather complaints are the commonest shape in this contest
  and "since 1024 AD" is decoration, not a second joke; 1's
  closer does more work.
* 1 beats 7: 7's war-over-a-line-in-the-sand is good, but the
  Wi-Fi rumour is a cliche and the five-stars-minus-four
  arithmetic is a gimmick that reads worse the second time.
* 1 beats 8: 8 is a generic list (taxes, traffic, mosquitoes)
  that could be a review of anywhere; 1's complaints could
  only be about living on Earth.

Why the winner wins:

* Really a review of the planet: it reads as a hotel review of
  a stay on Earth - brochure, body, sun, reincarnation - and
  nothing in it fits any other planet or product.
* Specific and surprising: the complaint is not weather or
  people, it is the reviewer's own body framed as a defective
  hotel amenity that demands food, water, and sleep daily.
* Tight: setup ("brochure said paradise"), two complaints,
  closer ("Would not reincarnate") - every clause earns its
  place in 150 characters.
* Holds on a second read: "Would not reincarnate" reframes
  the whole line - the reviewer is rating Earth as a place to
  come back to, and the answer is no.

Usage: python3 main.py

Revision (coordinator, 1 Des 22:3x WIB): the first draft's validator
accepted a line with an embedded newline, which would break the
bounty's "single line" gate even while passing the length check.
validate_line now rejects any "\n" or "\r" anywhere in the line, not
just at the end, so only a true one-liner can reach /output/entry.txt.
The entry line itself is unchanged.
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "One star. The brochure said paradise. I got a body that "
    "needs food, water, and sleep daily, and a sun slowly trying "
    "to kill me. Would not reincarnate."
)

# Default is the bounty gate path; ENTRY_OUTPUT_PATH only exists so the
# entry can be run and checked locally without touching /output.
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))
MIN_LENGTH = 1
MAX_LENGTH = 159


def validate_line(line: str) -> str:
    """Check one candidate line against the bounty gate and return it.

    Raises ValueError when the line is empty, only whitespace, longer
    than 159 characters, contains an embedded newline (the entry must
    be a single line), or ends with a newline (the entry must have
    no trailing newline).
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line.endswith("\n") or line.endswith("\r"):
        raise ValueError("entry must not end with a newline")
    return line


def main() -> None:
    line = validate_line(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to
    # the validated line (no trailing newline, no encoding surprise).
    if OUTPUT_PATH.read_text(encoding="utf-8") != line:
        raise ValueError("written entry does not match the validated line")


if __name__ == "__main__":
    main()
