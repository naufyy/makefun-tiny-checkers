# makefun-tiny-checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A compact English draughts engine in a single Python file: bitboard move generation with forced-capture chains, alpha-beta search with a transposition table, quiescence on captures, and an embedded endgame tablebase built at startup by retrograde analysis. This fourth entry is v42: deterministic pacing plus a tablebase picker fix. The pacing governor now runs on node counts instead of wall-clock seconds, so a replay of the same game reproduces the same moves byte for byte; the only remaining clock use is an emergency brake past 330 seconds of cumulative thinking. The tablebase build gate is gone, so the same nine slices are built on every run. At the root, the tablebase picker now also accepts the immediate win where the opponent has no move at all, which matters because the first tie-break is plies to spare.

## Local results

- Trial 0 of the packed entry: Elo 1429 (W8 D10 L6), 284.1 seconds of total thinking, longest move 0.71 seconds, no timeout losses, all 24 games completed.
- Determinism check: shifting the clock by plus or minus 15 percent still produced the identical 40 moves.
- The committed `main.py` is the kit's `makefun compress` output (4088 bytes) and unpacks to the identical source.
- The previous entry v35 timed out in its official trial and scored 0, so under the Force_Last rule this entry also restores a working score for the account.
- Design ceiling, measured over fifteen rejected variants: no tested change beat the v36b baseline this engine descends from, except the tablebase conversion ideas that became v41 and then v42.
