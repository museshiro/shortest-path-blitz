# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/museshiro/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/museshiro/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [Shortest Path Blitz: Fastest Solver Wins bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6): the fastest exact single-source shortest path solver in Python 3.13 (standard library only) for large sparse directed graphs with non-negative integer weights.

## How it works

- Queries are grouped by distinct source; one Dijkstra run (binary heap) per source, stopping as soon as every target of that source is settled.
- Repeated query pairs are answered from one computation; `s = t` answers `0` without any search.
- Flat CSR adjacency (`head`/`to`/`wt` arrays) built with strided slices; exact integer distances (no floats, so answers past 2^53 stay exact).
- Distances live in a single list reset via a touched-list (no O(N) re-allocation per source); imports are minimal (`os`, `heapq`) for fast startup.

## Run it

```sh
python3 main.py
```

The program reads the case from `/input/<id>.in` (the only file in `/input`) and writes the answers to `/output/<id>.out` — one exact integer distance per query line, in input order, or `-1` when unreachable. Standard input/output are not used. For local testing the directories can be overridden with `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`.
