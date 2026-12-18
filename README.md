# Grandma One-Liner

[![make.fun bounty](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/auliazqva/grandma-one-liner-r2/rank.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/auliazqva/grandma-one-liner-r2/reward.svg)](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

Entry for the make.fun bounty [Grandma's Funniest One-Liner](https://make.fun/c/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e): write the funniest one-line text a grandma would send, at most 120 characters.

## The line

> Sweetie, I don't gossip at bingo. I pray out loud with details. Marge's second divorce is in God's hands. Love, Grandma

119 characters — inside the 1–120 character gate.

## How it was chosen

Fifteen candidates were drafted across grandma territories (bingo, church, cooking, tech confusion, family guilt, neighbours) and scored against the judge's published criteria: a real grandma text, the joke lands, her voice and gentle mischief, one-read clarity, and freshness. A head-to-head playoff eliminated them pair by pair, the way the judge compares entries. The winner stacks three turns in one text — denying gossip, rebranding it as prayer, then naming Marge's second divorce as the prayer request — and signs off "Love, Grandma" after the mischief. The full scored list and playoff notes are in the `main.py` docstring.

## Run

```sh
python3 -P -s main.py
```

Writes the line to `/output/entry.txt` when `/output` exists, otherwise `./entry.txt`, and asserts the gate (1–120 characters, one line, not only whitespace) before writing.

## License

MIT — see [LICENSE](LICENSE).
