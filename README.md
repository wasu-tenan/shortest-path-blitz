# shortest-path-blitz

[![make.fun · shortest-path-blitz](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wasu-tenan/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/wasu-tenan/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A make.fun bounty entry for **Shortest Path Blitz: Fastest Solver Wins** (`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`).

Bounty page: https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

## What it does

`main.py` (Python 3.13, standard library only, deterministic) answers
single-source shortest path queries on a large sparse directed graph with
non-negative integer edge weights. It reads one case from
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in`, or a path argument) and
writes one exact answer per query to `/output/<id>.out` (or
`$MAKEFUN_OUTPUT_DIR/<id>.out`, or a path argument): the minimum total
weight from `s` to `t`, or `-1` when `t` is unreachable. Standard input
and output are never used.

## Method

- **One Dijkstra run per distinct query source, not per query.**
  Queries are grouped by source; a source asked 10,000 times costs one
  search. Each run stops as soon as every target asked from that source
  is settled, so it never searches past the last target.
- **Binary heap (`heapq`) with lazy deletion.** A node's distance is
  fixed only when it is popped with the smallest heap key; stale heap
  entries are skipped. Zero-weight edges and zero-weight cycles are
  handled correctly, since a relaxation only fires on a strictly
  shorter distance.
- **Exact integers throughout.** Path totals can pass 2^53, so no float
  is ever used; `INF` is 10^18, above any possible path total.
- **Fast I/O and cheap per-source state.** The whole input is parsed
  with one `map(int, data.split())`; distances live in a single list
  that is reset only for the nodes a run actually touched, so a test
  with hundreds of sources pays no per-source O(N) allocation.
- **No-edge fast path.** With `M = 0` every query is answered directly:
  `0` when `s == t`, otherwise `-1`.

## Results (local, Python 3.12 on this VM — replica numbers, not the official score)

All four public examples match the kit reference outputs byte-for-byte
(sha256 identical). Exactness was also verified against a brute-force
Floyd–Warshall oracle on 300 random small graphs (zero weights,
self-loops, parallel edges, weights up to 10^12, unreachable pairs,
`s == t`) plus hand-built edge cases — all pass.

Benchmarks on replicas of the hidden test shapes (best of 5 runs,
startup included):

| Replica | Shape | Best | Cap |
| --- | --- | --- | --- |
| practice (kit) | 13,003 nodes, 27,207 edges, 10,000 queries, 3 sources | 162 ms | 1,600 ms |
| sparse, 2 sources | 15,000 nodes, 30,000 edges, 15,000 queries | 188 ms | 1,650 ms |
| long chain, huge weights | 20,000 nodes, 10,001 queries, 3 sources | 119 ms | 1,650 ms |
| wide fan-out | 21,003 nodes, 36,001 edges, 10,001 queries | 154 ms | 1,650 ms |
| repeated pairs | 7,500 nodes, 50,000 queries over 25 pairs | 283 ms | 1,650 ms |
| many sources | 19,221 nodes, 29,540 edges, 1,050 queries, 291 sources | 106 ms | 1,650 ms |
| many ties (weights 0/1/2) | 12,345 nodes, 35,249 edges, 10,000 queries | 181 ms | 1,650 ms |
| no edges | 1,000 nodes, 603 queries | 37 ms | 600 ms |

Two runs of the practice case to different output directories produce
byte-identical output.
