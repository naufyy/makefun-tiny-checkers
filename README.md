# makefun-tiny-checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A compact English draughts engine in a single Python file: bitboard move generation with forced-capture chains, alpha-beta search with a transposition table, quiescence on captures, and a fixed node budget per move so replays stay deterministic. This first entry is the time-safe calibration build (v23s-safe), tuned to finish a full 24-game trial well inside the 360-second thinking clock.

## Calibration results (local practice trial 3)

- Readable source, before packing: Elo 1249 (W4 D13 L7), 215.8 seconds of thinking over 24 games, longest move 0.77 seconds.
- The packed `main.py` committed here, re-run on its own: Elo 1196 (W3 D15 L6), 235.1 seconds of thinking, longest move 0.62 seconds.

Both runs stay inside the trial limits (360 seconds total, 10 seconds a move). Later entries in this repository series will trade some of that safety margin for search strength.
