# mst-blitz-fastest-solver-v2

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://github.com/zhangzy3g-code/mst-blitz-fastest-solver-v2/blob/main/LICENSE)
[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-green.svg)](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fast exact minimum-spanning-tree solver in a single Python file, built for
the make.fun bounty
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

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
