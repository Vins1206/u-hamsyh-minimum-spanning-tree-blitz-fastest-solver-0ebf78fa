# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Vins1206/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Vins1206/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver in pure-stdlib Python 3 (`main.py`).

It reads the graph from the only file in `/input` (`<id>.in`: first line
`n m`, then `m` lines `u v w` with 0-based endpoints and
`0 <= w < 2^62`) and writes one integer to `/output/<id>.out`: the exact
total weight of a minimum spanning tree, or `-1` when the graph is not
connected. A single vertex answers `0`. Stdin/stdout work as a local
fallback when `/input` is absent.

Algorithm: Kruskal. Edges are parsed as exact Python ints (split+map for
small inputs; the C JSON scanner, imported lazily, for large ones where
its import cost pays off), sorted by weight with `itemgetter(0)`, then
scanned once with an iterative union-find (path halving, union by size,
same-parent quick reject). The scan stops as soon as `n - 1` edges are
taken; loops and parallel edges need no special casing, and the total
stays an exact integer past `2^63`.

## License

MIT. SPDX-License-Identifier: MIT
