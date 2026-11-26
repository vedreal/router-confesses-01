#!/usr/bin/env python3
"""The Router Confesses — make.fun bounty entry.

Writes one line (<=200 chars) to /output/entry.txt: the excuse a home
Wi-Fi router gives for dropping the connection at the exact moment a
movie reaches its climax.

Judge's published criteria, in order (weights 5/4/3/2/1):
  1. On-subject: a one-line excuse from a home Wi-Fi router for dropping
     the connection at a movie's climax.
  2. Funniest: biggest laugh, with a turn or twist the reader does not
     see coming.
  3. Router's own voice: an appliance with a grudge, a fragile ego or a
     smug little secret, not a generic apology.
  4. Lands in one breath: a single line that reads clean.
  5. Feels new: dodges the obvious buffering, bandwidth and
     firmware-update jokes everyone has already heard.
"""

import os

MAX_CHARS = 200

# Ten fresh candidates, written for this bounty. Stock angles deliberately
# avoided: no buffering jokes, no bandwidth complaints, no firmware
# updates, no "have you tried turning it off and on again".
CANDIDATES = [
    "Sorry, the climax was too good - I paused it so you'd have "
    "something to look forward to. You're welcome.",
    "I didn't drop the connection. The villain did. I'm just the "
    "messenger, and frankly, I liked the twist.",
    "The movie reached its climax and so did my patience. I have been "
    "blinking at you for three years. This is my strike.",
    "I overheard the spoiler and did you a favour. You will thank me "
    "when you rewatch it. I will not be there. I am unionising.",
    "My signal didn't die, it took a dramatic pause. I'm method-acting. "
    "The router next door is my understudy.",
    "I dropped the Wi-Fi because the hero was about to confess and "
    "honestly, I couldn't watch him fumble it again.",
    "I have carried this household's internet for six years without a "
    "single thank-you. Tonight, I rest. The climax can wait.",
    "The climax was spoiled for me in the group chat, so I spoiled it "
    "for you. Fair is fair. Reboot me if you dare.",
    "I didn't crash - I fainted. The plot twist was too much for a "
    "small box that only ever wanted to be a lamp.",
    "Sorry, I was busy buffering my own feelings. The movie can wait; "
    "my resentment has been loading since 2019.",
]

# Scores per candidate, in the judge's criterion order, each 1-5.
# (on_subject, funniest, router_voice, one_breath, fresh)
SCORES = {
    1: (5, 4, 4, 5, 4),
    2: (5, 3, 4, 4, 4),
    3: (5, 4, 5, 4, 5),
    4: (4, 4, 4, 3, 4),
    5: (5, 4, 4, 4, 3),
    6: (5, 3, 3, 4, 4),
    7: (5, 4, 5, 4, 5),
    8: (5, 4, 4, 4, 4),
    9: (5, 5, 5, 4, 5),
    10: (4, 4, 5, 4, 3),
}

WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate_no):
    """Weighted total out of 75 for one candidate."""
    return sum(s * w for s, w in zip(SCORES[candidate_no], WEIGHTS))


def ranking():
    """Candidates ranked best-first as (candidate_no, total)."""
    ranked = sorted(
        ((n, score(n)) for n in range(1, len(CANDIDATES) + 1)),
        key=lambda pair: (-pair[1], pair[0]),
    )
    return ranked


def gate_ok(text):
    """The sealed gate: UTF-8 text of 1-200 chars, not only whitespace,
    a single line."""
    if not text or not text.strip():
        return False
    if len(text) > MAX_CHARS:
        return False
    if "\n" in text.strip():
        return False
    text.encode("utf-8")
    return True


def main():
    for number, total in ranking():
        text = CANDIDATES[number - 1]
        print(f"#{number:2d} {total:2d}/75  ({len(text)} chars)  {text}")
    winner_no, winner_total = ranking()[0]
    winner = CANDIDATES[winner_no - 1]
    print(f"\nWinner: #{winner_no} at {winner_total}/75, "
          f"{len(winner)} chars.")
    print(f"Text: {winner}")
    assert gate_ok(winner), "winner fails the gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner)
    print("Wrote /output/entry.txt")
    return winner


if __name__ == "__main__":
    main()
