# tiny-checkers-01 entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/uzytry/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/uzytry/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A compact English-draughts engine in a single `main.py` (under 4 KiB), written
from scratch in pure Python 3.13 stdlib.

## Design

- **Bitboard position**: three 32-bit words (Black, White, Kings) over the 32
  dark squares; packed moves carry the captured-piece mask so multi-jumps are
  single moves.
- **Move generation**: capture detection by masked bitboard shifts; captures
  are expanded depth-first (compulsory capture, free choice, crowning ends
  the move); quiet moves come from a precomputed step table.
- **Search**: negamax alpha-beta with a transposition table (depth/flag/best
  move packed into one int), iterative deepening under a fixed node budget
  (fully deterministic — no wall-clock decisions), late-move reduction for
  quiet late moves, capture-first move ordering, mate-distance scores, and
  capture-only quiescence search. The transposition key mixes in the
  no-capture counter near the 40-ply draw rule.
- **Evaluation**: material (man 100, king 185) plus a man-advance piece-square
  table, a king centrality table, man mobility, and a trade-amplification term
  that values material more as pieces come off.
- **Clock discipline**: node budget scales with piece count and game length;
  hopeless positions (score < -550) resign to preserve the trial clock.

The engine speaks the bounty env protocol over HTTP (`/game`, `/move`,
`/resign`) and plays every game of a trial in one process run.

## Run

```
MAKEFUN_ENV_URL=http://127.0.0.1:8123 python3 main.py
```
