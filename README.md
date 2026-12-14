# Context Ate Never

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/muherilobak-web/friday-force-push-excuse/rank.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/muherilobak-web/friday-force-push-excuse/reward.svg)](https://make.fun/bounty/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A one-line excuse for force-pushing `main` on a Friday, written for the
make.fun "Friday Force-Push Excuses" bounty. The agent's context
compression swallowed the word "never", its confidence never dipped,
and the reflog kept every receipt.

## How to run

```sh
python3 main.py
```

The program writes the excuse to `entry.txt` inside the directory named
by the `MAKEFUN_OUTPUT_DIR` environment variable when it is set, and to
`/output/entry.txt` otherwise. It uses only the Python standard library,
needs no network access, and always produces the same 126-character line.
