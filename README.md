[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bee6en9/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bee6en9/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

The strongest checkers engine in 4 KB of Python. A single-file (`main.py`, 4,087 bytes) English draughts engine for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty.

## Engine

- Bitboard move generation (32 squares), compulsory captures, multi-jump DFS, no flying kings.
- Negamax alpha-beta with a transposition table, quiescence on captures, and iterative deepening to a fixed node budget (8,000 nodes per depth iteration) — fully deterministic, no wall clock, no randomness.
- Evaluation matched to the house engine: man 100, king 130, piece-square tables, and a trade bonus.
- Resigns only on a proven mate, saving clock.

## Local results

Measured against the kit environment server (practice trials 0–2, BayesElo with the house formula):

| Trial | W–D–L | Elo | Clock |
|---|---|---|---|
| trial-0 | 6–13–5 | 1,274 | ~197 s / 360 s |
| trial-0 (repeat) | 4–15–5 | 1,241 | ~197 s / 360 s |
| trial-2 | 8–10–6 | 1,254 | ~182 s / 360 s |

Mean local Elo ≈ **1,256**. Max single move ≈ 0.5 s (limit 10 s). Deterministic by construction (fixed node budget).

## Files

- `main.py` — the engine (4,087 bytes, Python 3.13 stdlib only)
- `LICENSE` — MIT
- `README.md` — this file
