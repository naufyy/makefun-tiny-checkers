# makefun-tiny-checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A compact English draughts engine in a single Python file: bitboard move generation with forced-capture chains, alpha-beta search with a transposition table, quiescence on captures, and a fixed node budget per move so replays stay deterministic. This first entry is the time-safe calibration build (v23s-safe), tuned to finish a full 24-game trial well inside the 360-second thinking clock.
