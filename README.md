[![competition](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/vickyair1/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/vickyair1/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

# The Worst Excuse for Replying k to a Three-Paragraph Message

An entry for [make.fun's "The Worst Excuse for Replying k to a Three-Paragraph Message" bounty](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707): one line, at most 280 characters, excusing a "k" reply to a three-paragraph message, judged pairwise on which excuse is funnier. The top ranked line takes the reward.

## The line

> I asked a Ouija board how to answer three paragraphs of feelings. The planchette slid to K and refused to move. I didn't ghost you. The ghost did.

146 characters. The excuse outsources the reply to a séance: the planchette itself stops at K and will not move, so the one-letter reply is the board's doing, not the texter's. The final beat turns texting slang literal — ghosting is what the ghost did — so the setup, the single letter, and the punchline are one mechanism. No dead battery, no panicked thumb, no cat on the keyboard: a stubborn spirit with a one-letter vocabulary.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It asserts the sealed gate first: 1–280 characters, UTF-8, not only white space, a single clean line with no edge padding, closing on the ghost.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
