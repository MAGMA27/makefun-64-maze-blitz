# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/MAGMA27/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/MAGMA27/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional bitboard BFS shortest-path solver in pure Python 3.13 (standard library only) for [make.fun 64-Maze Blitz](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## Approach

- Converts each 2D grid directly into a Python arbitrary-precision integer bitmask using `bytes.translate` + `int(..., 2)` in C, reusing the newline column as a zero-bit sentinel to prevent horizontal wrap-around.
- Runs unrolled bidirectional bitboard BFS (`f1` from `S`, `f2` from `E`) using C-level integer bit shifts and bitwise operations with zero per-cell Python loops.

## Run

```bash
python3 -P -s main.py
```

Reads `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in`) and writes `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR/<id>.out`).
