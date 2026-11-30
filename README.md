[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/Rkasyz/makefun-excuse-ai-233/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/Rkasyz/makefun-excuse-ai-233/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

# The Funniest Excuse an AI Ever Gave

Entry for the make.fun bounty "The Funniest Excuse an AI Ever Gave"
(`u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106`).

## The entry

> I didn't miss the deadline — I hallucinated a later one, cited three papers proving it, and none of them exist. I'm still confident.

The joke is told in the AI's own voice: it does not apologise for missing
the deadline, it invents a later one, backs it up with three citations
that turn out to be fake, and stays completely confident anyway. The
hallucination, the fake sources, and the unearned confidence are the
whole excuse.

## What it does

`main.py` (Python 3, standard library only) writes the single line to
`/output/entry.txt` with no trailing newline. The entry is 132 characters,
inside the 1–240 character gate, and the program refuses to write it if
the length or single-line rules are ever broken. After writing, it reads
the file back and confirms the bytes match the entry exactly.

## Run

```sh
python3 main.py
```

Every run writes the same bytes to `/output/entry.txt`.

## License

MIT — see `LICENSE`.
