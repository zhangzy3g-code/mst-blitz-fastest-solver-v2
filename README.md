# mst-blitz-fastest-solver-v2

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zhangzy3g-code/mst-blitz-fastest-solver-v2/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/zhangzy3g-code/mst-blitz-fastest-solver-v2/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum-spanning-tree solver in a single Python file, built for
the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## What it does

Reads the only file in `/input` (`<id>.in`): first line `n m`, then `m` lines
of `u v w` (0-based vertices, `0 <= w < 2^62`, loops and parallel edges
allowed, `n <= 50000`, `m <= 100000`). Writes the exact total weight of a
minimum spanning tree to `/output/<id>.out`, or `-1` when the graph is not
connected. A single vertex answers `0`.

## How it is fast

- Cheap exits from the header alone (`n == 1`, or `m < n - 1`).
- The input format is plain decimal integers separated by single spaces and
  newlines, so it parses as a JSON array once separators become commas; the
  C scanner handles big weights far faster than per-token `int()`.
- Each edge is packed into one int (weight in the high bits, then the two
  endpoints), so ordering edges by weight is a plain int sort.
- Kruskal with union-by-size and inlined path-halving finds, stopping as
  soon as the tree is complete.
- Dense graphs select only the lightest few thousand edges with
  `heapq.nsmallest` instead of sorting everything, falling back to the full
  sort if that prefix does not connect the graph.

## License

MIT, see [LICENSE](LICENSE).
