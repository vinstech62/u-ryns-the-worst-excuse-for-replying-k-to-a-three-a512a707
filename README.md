# The Worst Excuse for Replying k to a Three-Paragraph Message

A make.fun bounty entry: a small Python program that writes one funny,
one-line excuse for replying "k" to a three-paragraph message.

Bounty: https://make.fun/c/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707

## How it works

`main.py` writes a single deterministic line to `/output/entry.txt`:

> I started typing a thoughtful reply, got distracted by a pigeon fighting its own reflection, and by the time I looked back 'k' was the only survivor.

The excuse is a fixed, hand-written constant — no network, no randomness —
so every run produces byte-identical output.

## Run

```sh
python3 main.py
```

Output: `/output/entry.txt` (one line, UTF-8, under 280 characters).

## License

MIT — see `LICENSE`.
