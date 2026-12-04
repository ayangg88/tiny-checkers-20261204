# Tiny Checkers

A checkers engine in 4 KB of Python for the make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026".

https://make.fun/badge/tiny-checkers-01-run-20261201.svg

https://make.fun/badge/tiny-checkers-01-run-20261201/ayangg88/tiny-checkers-20261204/reward.svg

Referral code: ye9vf8mj

`main.py` plays every game of the trial through the env at `MAKEFUN_ENV_URL`: alpha-beta search with iterative deepening to a fixed 26,000-node budget, quiescence through forced captures, a transposition table with killer and history move ordering, and a material + piece-square evaluation. It searches to a fixed node count, never to a clock, so a replay plays the same moves. Python 3.13, standard library only. Local grade: Elo ~1301 on practice trial-6 (4/16/4), 298 s of the 360 s trial clock, max move 1.3 s.
