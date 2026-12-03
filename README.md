# makefun-tiny-checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A compact English draughts engine in a single Python file: bitboard move generation with forced-capture chains, alpha-beta search with a transposition table, quiescence on captures, and a fixed node budget per move so replays stay deterministic. This second entry is v34: the v29 search (root alpha-beta window, single-integer transposition-table keys, leaner move ordering) at 0.85 of its full node budget, plus a pacing governor that watches the cumulative thinking time across the whole 24-game trial and throttles the per-move budget so the trial always finishes inside the 360-second total thinking clock.

## Local results

- Readable source form, local trials: Elo 1341 with 336.6 seconds of total thinking, and Elo 1380 with 306.0 seconds, all 24 games completed with no timeout losses.
- The packed `main.py` committed here, re-run on its own: Elo 1398 (W6 D10 L8), 308.4 seconds of total thinking, longest move 0.82 seconds, no timeout losses.

An earlier candidate for this slot (v29s80, the same search without the governor) was dropped after its packed trial reached the 360-second cap and lost its last games on time; the governor exists specifically to prevent that failure mode.
