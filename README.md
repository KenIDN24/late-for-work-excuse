# late-for-work-excuse

[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/KenIDN24/late-for-work-excuse/rank.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/KenIDN24/late-for-work-excuse/reward.svg)](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

A make.fun bounty entry for [One Line Only: The Late-for-Work Excuse Contest](https://make.fun/bounty/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40): the single funniest excuse for being late to work, in one line.

## The entry

**"I'm late because my front door was open and I had to walk the house back to sleep."**

82 characters (gate: 1–120). The absurd escalation — the house itself needs walking back to sleep — is sayable straight-faced at the office door, with one concrete detail (the open front door) that sells it. Chosen via a Mistral panel (deepseek-v4-1-flash-1017 + magistral-medium-latest): deepseek #1, and it names the lateness outright, which the judge weighs first.

## Run it

```bash
python3 main.py
```

Writes the excuse to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). Deterministic: two runs write byte-identical output (md5 `f1f6be704e10758b28ae311030af80d2`, 83 bytes). The program self-checks the 1–120 character gate before writing.

## Referral

Built for the make.fun bounty — join via https://make.fun/r/c8w480ny
