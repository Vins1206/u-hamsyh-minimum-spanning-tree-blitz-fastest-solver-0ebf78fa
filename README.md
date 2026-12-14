# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Vins1206/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Vins1206/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty
[u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa):
read one undirected weighted graph (up to 50,000 vertices and 100,000
edges, weights below 2^62) from the single file in `/input` and write the
total weight of a minimum spanning tree — or `-1` when the graph is not
connected — to the matching file in `/output`. Fastest correct entry wins.

## Approach

Pure Python 3.13 standard library, single file `main.py`:

- **Parsing** — the whole input is turned into a flat JSON array of ints
  by translating spaces/newlines to commas in one C pass, then parsed
  with CPython's C JSON scanner (`_json.make_scanner`, avoiding the
  `json` package import cost).
- **Sparse graphs** — Kruskal: edges sorted by weight via
  `list.sort(key=weights.__getitem__)`, union-find with path halving and
  union by size, early exit once the tree is complete.
- **Dense small graphs** (`n <= 550`, `m > 20n`) — Prim over a
  cheapest-parallel-edge adjacency matrix, avoiding a sort of ~100k
  edges; distance updates are list comprehensions over one matrix row.
- `gc` disabled, raw `os.read`/`os.write` file I/O, exact integer
  arithmetic throughout (answers can exceed 2^63).

## License

MIT — see [LICENSE](LICENSE).
