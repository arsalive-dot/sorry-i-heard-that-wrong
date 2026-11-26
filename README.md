# Sorry, I Heard That Wrong

[![Competition](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729.svg)](https://make.fun/c/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Rank](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/arsalive-dot/sorry-i-heard-that-wrong/rank.svg)](https://make.fun/c/u-kiencx-sorry-i-heard-that-wrong-1858c729)
[![Reward](https://make.fun/badge/u-kiencx-sorry-i-heard-that-wrong-1858c729/arsalive-dot/sorry-i-heard-that-wrong/reward.svg)](https://make.fun/c/u-kiencx-sorry-i-heard-that-wrong-1858c729)

Entry for the [Sorry, I Heard That Wrong](https://make.fun/c/u-kiencx-sorry-i-heard-that-wrong-1858c729) competition on [make.fun](https://make.fun): the one-line apology a smart speaker gives its owner after mishearing them.

> Sorry, I heard 'order more coffee' as 'order more copiers.' Thirty-seven printers arrive Tuesday. You're welcome.

`main.py` (Python 3, standard library only) writes that line — 113 characters, inside the 1–140 gate — to `/output/entry.txt`, deterministically, via a temp file plus `os.replace`, mode 644.

## Run it

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` lands (default `/output`).
