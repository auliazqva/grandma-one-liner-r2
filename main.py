# SPDX-License-Identifier: MIT
"""Grandma's Funniest One-Liner entry.

Gate: /output/entry.txt must be UTF-8, 1-120 chars, not only whitespace.
Judge criteria, most important first: (1) a funny one-line text a grandma
would send, (2) the joke lands with surprise / a sharp turn / warm punch,
(3) it sounds like grandma -- her voice, typing, gentle mischief,
(4) it works in a single read, (5) fresh, not a stock punchline.
Length for its own sake does not count.

Design: 15 candidates were drafted across grandma territories (bingo,
church, cooking, tech confusion, family guilt, weather, health, neighbours)
and scored 1-10 on each judge criterion. A playoff then eliminated them
head-to-head, exactly as the judge compares pairs, keeping the line that
wins on the earliest criterion where a pair differs.

Candidates (score = voice / lands / one-read / fresh, total /40):
 1. "Sweetie, I don't gossip at bingo. I pray out loud with details. Marge's second divorce is in God's hands. Love, Grandma"  10/10/10/9 = 39
 2. "Honey, the church ladies said my casserole was 'brave.' Brave is not a flavour. I am bringing two next Sunday. Love, Grandma"  9/8/9/8 = 34
 3. "Sweetie, I put your photo on the fridge and the milk went sour. Coincidence? Come visit and we will investigate. Grandma"  9/8/8/8 = 33
 4. "Darling, I typed 'LOL' at the funeral photos because I thought it meant lots of love. It did not. Call me. Grandma"  8/9/9/6 = 32
 5. "Honey, your grandfather says hi. He is asleep. He says hi in his sleep now, mostly to the refrigerator. Love, Grandma"  9/7/8/8 = 32
 6. "Sweetie, the doctor said walk more, so I walked to the bakery twice. That is cardio with a reward. Do not tell him. Grandma"  9/8/9/6 = 32
 7. "Darling, I joined the neighbourhood watch. Now I know whose bins are out early and whose husband is home late. Grandma"  9/8/9/7 = 33
 8. "Honey, I am not lost, the GPS lady is. She keeps recalculating like your uncle at tax time. Come get me, sweetie. Grandma"  8/7/8/7 = 30
 9. "Sweetie, I saved you the good chair, the one that does not wobble or judge. Your cousin gets the other one. Love, Grandma"  9/7/8/8 = 32
10. "Darling, my bridge partner cheats and wins. I respect it. I taught her everything except how to hide it. Grandma"  9/8/8/7 = 32
11. "Honey, I texted the pastor a grocery list by mistake. He replied 'amen to the butter.' We are both committed now. Grandma"  9/8/9/7 = 33
12. "Sweetie, the cat knocked over my plant and looked proud. Finally, someone in this house takes after me. Love, Grandma"  8/7/9/7 = 31
13. "Darling, I do not need a hearing aid. I hear exactly what I want, and lately that is very little of your uncle. Grandma"  9/8/9/6 = 32
14. "Honey, I won bingo and spent it all on bingo. The circle of life, but with better snacks and worse chairs. Grandma"  8/7/9/7 = 31
15. "Sweetie, I am learning emojis. This one means I love you, this one means soup is ready, choose wisely. Love, Grandma"  8/6/8/7 = 29

Playoff notes:
- Tech-confusion lines (4, 8, 15) are funny but recycled territory; they
  lose on freshness (criterion 5) to lines rooted in grandma's own world.
- Food/church lines (2, 11) are warm and very grandma, but the punch is
  gentler; they lose on criterion 2 to a sharper turn.
- Family-guilt lines (3, 9) land, yet the joke is aimed at the reader
  rather than revealing grandma herself, so voice scores a point lower.
- Final: candidate 1 vs 7 vs 2. Candidate 7 is sly, candidate 2 is sweet,
  but candidate 1 stacks three turns in one text -- denial of gossip,
  rebranding it as prayer, then naming Marge's second divorce as the
  prayer request -- so the laugh builds instead of arriving once. The
  sign-off "Love, Grandma" after the mischief is pure grandma typing:
  affectionate, unbothered, and clearly sending this to family.
  It also reads in one pass, needs no setup, and the specific detail
  (bingo, Marge, second divorce) makes it feel overheard, not stock.

Final line (119 characters, inside the 1-120 gate):
Sweetie, I don't gossip at bingo. I pray out loud with details. Marge's second divorce is in God's hands. Love, Grandma
"""

import os

ENTRY = (
    "Sweetie, I don't gossip at bingo. I pray out loud with details. "
    "Marge's second divorce is in God's hands. Love, Grandma"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.endswith("Love, Grandma"), "sign-off is part of the voice"
    out_dir = "/output" if os.path.isdir("/output") else "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and re-check the gate on exactly what landed on disk,
    # so a truncated or re-encoded write fails loudly instead of
    # silently submitting a different line than the playoff picked.
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY, "written entry differs from chosen line"
    assert 1 <= len(written) <= 120 and written.strip()
    print(ENTRY)
    print(f"({len(ENTRY)} characters -> {path})")


if __name__ == "__main__":
    main()
