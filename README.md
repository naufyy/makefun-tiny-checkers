# makefun-tiny-checkers

[![Competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/naufyy/makefun-tiny-checkers/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201)

A compact English draughts engine in a single Python file: bitboard move generation with forced-capture chains, alpha-beta search with a transposition table, quiescence on captures, and a fixed node budget per move so replays stay deterministic. This third entry is v35: the v34 search (root alpha-beta window, single-integer transposition-table keys, leaner move ordering) with a pacing governor, plus an embedded endgame tablebase built by retrograde analysis over all positions with up to 4 pieces, extended to selected 5-piece configurations. The tablebase resolves won and drawn endgames exactly instead of searching them.

## Local results

- The packed `main.py` committed here, re-run on its own: Elo 1425 (W8 D13 L3, spare 2346), 328.9 seconds of total thinking, longest move 0.84 seconds, no timeout losses, all 24 games completed.
- An earlier packing of the same source (4094 bytes, same engine) scored Elo 1468 (W6 D11 L7) with 322.9 seconds of total thinking in its own trial; the committed packing is the kit's `makefun compress` output (4075 bytes), which unpacks to the identical source.
- For comparison, the previous entry v34 scored an official Elo of 1370, and the v32 endgame-database candidate averaged Elo 1429 across its trials. The tablebase in v35 is fully verified: every stored position was checked against the retrograde solver with zero mismatches.
