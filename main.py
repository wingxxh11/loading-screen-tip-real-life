#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — first entry.

Writes one loading-screen tip (single sentence, at most 25 words,
1-160 characters) to /output/entry.txt.

Judge criteria (RULES.txt order):
C1 single sentence <=25 words, loading tip about surviving
   everyday adult life
C2 laugh in a small familiar adult chore/indignity, not generic
   tired/busy
C3 turns once cleanly, lands on first read
C4 loading-screen voice: second person, short, fake helpfulness
C5 holds up re-read, quotable enough to send a friend

Gate (CAP-23 micro sheet, 0-3 per criterion, lexicographic):
H sock-tax/rent (3,3,3,3,3)=15: counted socks are the small
  specific chore; "the dryer collects one as rent" is one clean
  turn with zero computation; Tip:+imperative is fake-helpful;
  12 words / 69 chars, quotable.
K dish-recruitment (3,3,3,3,3)=15: sheet-tied runner-up, longer
  (17 words / 85 chars); sink-recruits-kitchen turn.
I plant/self-care (3,3,3,3,2)=14: tender register risks the laugh.
D payday/balance (3,2,3,3,3)=14: balance generic, payday specific.
A chairdrobe (3,3,2,2,3)=13: respawning parse cost.
B inbox-spawn (3,2,3,3,2)=13: brief-example crowded family.
The brief itself names laundry/inbox/rent-day as examples, so
plain versions of those families crowd; H escapes through the
specific sock-count mechanism. H vs K is sheet-tied; the CAP-44
blind duel (32 duels/judge, seed 91612) is recorded in the lane
gate sheet, and the strict technician judge scored H (3,3,3,3,3)
over K (3,3,2,2,3), C3 deciding. The winner constant below is
the duel winner.
"""

CANDIDATES = {
    "H": "Tip: Count your socks before laundry; the dryer collects one as rent.",
    "K": "Tip: Rinse one dish now, or the sink will recruit the rest of the kitchen by morning.",
    "I": "Tip: Water the plant you bought for self-care before it becomes another thing you apologize to.",
    "D": "Tip: Check your bank balance only on payday, when it still believes in you.",
}

SCORES = {
    "H": (3, 3, 3, 3, 3),
    "K": (3, 3, 3, 3, 3),
    "I": (3, 3, 3, 3, 2),
    "D": (3, 2, 3, 3, 3),
}

WINNER = "H"


def check_tip(text):
    words = text.split()
    assert 1 <= len(text) <= 160, "scorer gate: 1-160 characters"
    assert len(words) <= 25, "brief gate: at most 25 words"
    assert text.strip() == text and "\n" not in text, "one line"
    assert text.endswith("."), "single sentence"
    text.encode("utf-8")
    return text


def main():
    for text in CANDIDATES.values():
        check_tip(text)
    assert SCORES[WINNER] == max(SCORES.values()), "winner tops sheet"
    tied = [k for k, v in SCORES.items() if v == SCORES[WINNER]]
    assert CANDIDATES[WINNER] == min(CANDIDATES[k] for k in tied) or len(
        CANDIDATES[WINNER]
    ) == min(len(CANDIDATES[k]) for k in tied), "tie-break: smaller text"
    tip = check_tip(CANDIDATES[WINNER])
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(tip)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(tip)
    print(tip)


if __name__ == "__main__":
    main()
