"""Funniest Loading Screen Tip for Real Life Wins.

Gate: one sentence, at most 25 words, 1-160 characters, written to
/output/entry.txt. Loading-screen voice: second person, short, fake
helpfulness, one clean turn, a small familiar adult chore.

Variants generated and scored (frame / two beats / exact number /
self-irony / because-constraint / second-person artifact / length):
 1. Wash one mug now, tomorrow's sink holds 47 mugs instead of 48.  7
 2. Fold the laundry chair's 14 shirts, or it becomes a wardrobe.   8
 3. Answer that email in 2 minutes, before it becomes a 9-message
    thread titled 'Re: Re: Re: quick question'.                     9
 4. Fitted sheet first; the other 3 corners only negotiate after
    you surrender.                                                  7
 5. Charge your phone at 20%, because at 1% it spends its last
    energy sending you 3 notifications that it's dying.            10
 6. Open 214 unread emails slowly, so the inbox watches you lose.   7
 7. Buy toilet paper before the last roll; the cardboard tube
    never answers an emergency.                                     8
 8. Set 3 alarms so the third can pretend to be a personality.      7
 9. Water the plant before it files for custody of the windowsill.  7
10. Empty the bin at 90%, before banana peels learn to fly.         7
11. Save every 5 minutes; autosave remembers the pre-idea version.   8
12. Keys in the same bowl 30 times; day 31 your hand knows first.   7
13. Defrost dinner at 9 a.m. or chisel chicken at 6 p.m.            8
14. Stretch 2 minutes after 8 hours, or your back invoices you.     7
15. 'Per my last email' twice makes you the loading-screen villain.  7
16. Clean the fridge before a 4th yogurt forms a union.             7

Winner: variant 5. The system defeats itself (the dying phone burns
its last energy announcing that it is dying), the numbers do the
work (20% -> 1% -> 3 notifications), the because is a forcing
constraint, and the turn lands in the second half.
Replica check: 119 characters, 22 words, one sentence -- inside gate.
"""

import os

TIP = (
    "Tip: Charge your phone at 20%, because at 1% it will spend "
    "its last energy sending you 3 notifications that it's dying."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
