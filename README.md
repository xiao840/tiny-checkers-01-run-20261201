# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/xiao840/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/xiao840/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A from-scratch checkers engine in 4 KB of Python. Bitboards, negamax with alpha-beta and iterative deepening, a transposition table, killer-move ordering, and quiescence through forced captures. The evaluation scores men and kings with piece-square tables and a leader bonus that grows as pieces come off. The search is deterministic: fixed node budgets, no wall clock, no randomness. Standard library only; it talks HTTP to the game server.

## Run it

```sh
python3.13 main.py
```

It reads the game server URL from the `MAKEFUN_ENV_URL` environment variable.

---

Entered on [make.fun](https://make.fun/?ref=9pvfdbwe&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
