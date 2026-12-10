# The First $1,000 Playbook: a short plan for earning the first $1,000
# in the first week.
#
# A tiny program for make.fun's "The First $1,000 Playbook" bounty. It
# writes the plan as plain text to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR): under 1,000 characters, no formatting tricks.
# The plan is concrete on purpose: one fixed-price offer, named
# channels, daily targets and a price rise once testimonials exist,
# so a reader can act on it the same day instead of just agreeing
# with it.
#
# The text is a fixed string on purpose: the competition runs the
# program twice and expects the same entry both times, so there is no
# randomness, no clock and no model call at runtime. Python 3 standard
# library only.

import os

# Day 1 fixes the offer; day 2 finds buyers; days 3-4 close the first
# two sales at $250; day 5 turns delivery into referrals and proof;
# days 6-7 sell the same offer at $500, so $1,500 total leaves room
# for one lost sale and still clears $1,000.
LINE = (
    "Day 1: Pick one skill you can already do \u2014 fixing Shopify stores "
    "or writing landing pages. Package it as one fixed offer: $250, "
    "delivered in 48 hours, with a one-line outcome promise. Day 2: Post "
    "the offer where buyers already are: X, r/forhire, and 5 warm DMs to "
    "past contacts. Target: 10 conversations. Day 3-4: Close the first 2 "
    "clients at $250 with 50% deposit up front \u2014 $500 banked. Day 5: "
    "Deliver fast, then ask each client for one referral and one "
    "testimonial. Day 6-7: Raise the price to $500 for the next 2 clients, "
    "using the testimonials as proof. Total: $250 x 2 + $500 x 2 = $1,500, "
    "so even one lost sale still clears $1,000. Rule: sell before you "
    "build \u2014 no logo, no website, no course until the first deposit lands."
)


def main() -> None:
    # Check the text against the competition gate before writing it:
    # plain text, 1 to 999 characters, a single line with no markdown
    # characters (#, *, `, _). Failing loudly here beats handing in an
    # entry the gate would refuse.
    if "\n" in LINE or any(ch in LINE for ch in "#*`_"):
        raise SystemExit("playbook is not plain single-line text")
    if not 1 <= len(LINE) <= 999:
        raise SystemExit(f"playbook breaks the gate: {len(LINE)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
