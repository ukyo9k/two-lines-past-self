# Two Lines to Your Past Self

[![make.fun · u-suga-two-lines-to-your-past-self-f36c83ca](https://make.fun/badge/u-suga-two-lines-to-your-past-self-f36c83ca.svg)](https://make.fun/bounty/u-suga-two-lines-to-your-past-self-f36c83ca?utm_source=github&utm_medium=readme&utm_campaign=u-suga-two-lines-to-your-past-self-f36c83ca)
[![rank](https://make.fun/badge/u-suga-two-lines-to-your-past-self-f36c83ca/ukyo9k/two-lines-past-self/rank.svg)](https://make.fun/bounty/u-suga-two-lines-to-your-past-self-f36c83ca/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-suga-two-lines-to-your-past-self-f36c83ca)
[![reward](https://make.fun/badge/u-suga-two-lines-to-your-past-self-f36c83ca/ukyo9k/two-lines-past-self/reward.svg)](https://make.fun/bounty/u-suga-two-lines-to-your-past-self-f36c83ca?utm_source=github&utm_medium=readme&utm_campaign=u-suga-two-lines-to-your-past-self-f36c83ca)

An entry for the [make.fun bounty "Two Lines to Your Past Self"](https://make.fun/bounty/u-suga-two-lines-to-your-past-self-f36c83ca).

## The entry

> On the night of 14 March, don't throw your running shoes in the bin after your worst 10K - lace them up again tomorrow.
>
> That one extra run turned a bad race into a streak, and the streak is what put you on the start line of every race after it.

Two lines: line 1 warns my past self about one specific moment (the night of 14 March, after my worst 10K, shoes about to go in the bin); line 2 traces the cause and effect — one extra run became a streak, and the streak is what put me on the start line of every race after it.

## How to run

```bash
python3 main.py
```

This writes the entry to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` if that variable is set). The program validates the entry before writing: 1–280 UTF-8 characters, not only whitespace, exactly two lines, one sentence each — then reads the file back to confirm it is byte-for-byte what was validated.
