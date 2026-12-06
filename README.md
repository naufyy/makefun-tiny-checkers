# makefun-tiny-checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A compact English draughts engine in a single Python file: bitboard move generation with forced-capture chains, alpha-beta search with a transposition table, quiescence on captures, and an embedded endgame tablebase built at startup by retrograde analysis. This fifth entry is v46: the same deterministic engine as v42, with the tablebase rebuilt to fit the trial limits that timed out the last two entries. The solver and the stored tables now use typed arrays instead of dicts and lists of Python objects, which cuts the startup build to 265 seconds and the peak memory to 462 MB on one core. The heaviest slice (KKKvKK, the only five-piece slice) and one medium slice are dropped, leaving the three-piece base plus seven four-piece slices, 6,658,766 entries in total. The pacing governor runs on node counts instead of wall-clock seconds, so a replay of the same game reproduces the same moves byte for byte; the only remaining clock use is an emergency brake past 330 seconds of cumulative thinking.

## Local results

- Two local trials of the packed entry: Elo 1397 (W8 D12 L4) and Elo 1422 (W8 D10 L6), 263.9 and 290.2 seconds of total thinking, longest move 0.81 seconds, no timeout losses, all 24 games completed in both. Spare plies 2408 in both trials.
- Correctness: the compact solver's output was compared entry by entry against the previous dict-based solver on the three-piece base and the KKKvK slice and matched exactly, including every lookup.
- Determinism check: shifting the clock by plus or minus 15 percent still produced the identical 40 moves.
- The committed `main.py` is the kit's `makefun compress` output (4055 bytes) and unpacks to the identical source.
- The previous entries v35 and v42 both timed out in their official trials and scored 0, so under the Force_Last rule this entry also restores a working score for the account.
- A sibling build that also adds the KKMvM slice by building each orientation separately measured Elo 1344 and 1350 locally, so the leaner tablebase was kept.
- Trial limits this build is sized for: 1,410 seconds of wall time and 512 MB of memory, both shared with the house engines on one CPU.
