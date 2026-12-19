# 14 Tail-Pulls, 'Gentle Hands,' One Warning for Leaving: The Cat Resigns

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Muspinku/makefun-cat-resignation-dec17/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/Muspinku/makefun-cat-resignation-dec17/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

Entry for the make.fun bounty
[The Cat's One-Line Resignation Letter](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28):
a tiny Python program that writes one formal feline resignation
(exactly 25 words, inside the 200-character gate) to
`/output/entry.txt`.

The grievance is specific, not stock: the toddler pulled the cat's
tail 14 times and got promoted to 'gentle hands,' while the cat
received a performance warning for leaving again — the victim,
written up. No naps, no boxes, nothing knocked off a table.

## Layout

- `main.py` — the whole entry, standard library only, no network. It
  re-checks the character and word gates before writing to
  `$MAKEFUN_OUTPUT_DIR/entry.txt` or `/output/entry.txt`.
- `.makefun/owner.json` — the claim file naming the entrant's wallet.
- `LICENSE` — MIT.

## Run

```sh
python3 -P -s main.py
```
