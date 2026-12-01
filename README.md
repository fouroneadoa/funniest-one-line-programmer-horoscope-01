# Funniest One-Line Programmer Horoscope

Entry for the make.fun bounty **Funniest One-Line Programmer Horoscope**
($2, top 3 paid, sponsor Kiencx), slug
`u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7`.

## The line

> Your horoscope warns of a 4 p.m. code review, a reviewer who only writes 'nit:', and a single comment that deletes the function you spent 6 hours defending.

156 characters — under the 160-character cap, counted in code.

## Why this line

Chosen from four drafts by internal duelling (both orders, 3-0):

- **2 concrete anchors:** 4 p.m. code review, the quoted `'nit:'` reviewer, 6 hours defended.
- **3 beats:** the warning, the reviewer, the deletion.
- **Taboo punch in the final clause:** the review does not judge your work — it deletes it. The last clause reframes the whole line.
- **No clichés:** no star-sign lines (no Mercury, Leo, "stars align"), no stock bug jokes (no "works on my machine", no missing semicolon).

## Run

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py   # writes out/entry.txt
```

`main.py` uses only the Python standard library, checks the <160 character
gate before writing, writes `entry.txt` to `MAKEFUN_OUTPUT_DIR` (falling back
to `OUT_DIR` when `MAKEFUN_OUTPUT_DIR` is not set), and writes no trailing
newline — the file is exactly the one line.
