[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/amamiyabrothers/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/amamiyabrothers/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

`main.py` is the whole engine: a deterministic checkers player in under
4,096 bytes of Python 3.13 standard library, built for the make.fun
competition "The strongest checkers engine in 4 KB of Python".

## How it plays

- Board: the 32 dark squares. Captures are compulsory, with a depth-first
  multi-jump search; crowning a man ends the move.
- Search: negamax alpha-beta with a transposition table, quiescence on
  captures only, iterative deepening, and two killer moves per ply.
- Evaluation: material (man 100, king 140) plus piece-square tables and
  an endgame trade term that pushes the side ahead to convert as pieces
  come off the board.
- Deterministic by construction: every move is sized by a fixed node
  budget (60k / 30k / 15k nodes, ramped down as the trial's total node
  count grows), so a replayed trial plays exactly the same moves. No
  clock reads, no unseeded randomness. The 40-ply no-capture rule is
  tracked inside the search. Move-for-move identical to the readable
  prototype on 36 test positions (start, tactics, king endgames, random
  midgames).

## How it runs

The engine is a client of the environment at `MAKEFUN_ENV_URL`: it POSTs
`/game` to get the game in play and `/move` to play, until the trial
reports done.

    MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py

## Size

- `main.py`: 4,054 bytes (limit 4,096)
- Whole repo: under 8,192 bytes, no file over 4,096.

## License

MIT — see LICENSE.
