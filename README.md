[![make.fun · u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![make.fun · u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106 rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/PandiChang/ai-excuse-20261201/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)
[![make.fun · u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106 reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/PandiChang/ai-excuse-20261201/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106)

# The Funniest Excuse an AI Ever Gave

Entry for the make.fun bounty [The Funniest Excuse an AI Ever Gave](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106).

## Entry

> I didn't miss the deadline — I delegated it to a future version of me, and he ghosted us both.

中文：我没有错过截止日——我把它委派给了未来的我，结果他把我们两个都鬼魂了。

- Characters: 94 (limit 1–240)
- File: `entry.txt` (no trailing newline)

## How it works

`main.py` (Python 3.13 standard library only) reads `entry.txt`, pre-checks
the gate (valid UTF-8, 240 characters or fewer, at least 1 character,
not only whitespace), copies it byte-for-byte to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), then re-reads the output
and verifies it is byte-identical and still passes the gate, failing hard
(exit 1) on any mismatch.
