# MST Blitz Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/AndryXSad/mst-blitz-solver-01/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/AndryXSad/mst-blitz-solver-01/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver for the [Minimum Spanning Tree Blitz:
Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun. Python 3.13, standard library only, no network.

## How it runs

For each test case the program reads the graph from the single `*.in` file
in `/input` and writes one line — the exact MST total weight, or `-1` when
the graph is not connected — to `<id>.out` in `/output`.

Input format: first line `n m`, then `m` lines `u v w` (0-based vertices,
`0 <= w < 2^62`). A single vertex answers `0`. The answer can exceed 2^63
and is written in full.

## Algorithm

Kruskal's algorithm with exact integer arithmetic:

1. **Fast parse** — the whole file is split to integers in one C-level
   pass (`bytes.split` + `map(int, ...)`), streamed straight into edge
   triples without materialising an intermediate number list.
2. **Order by weight** — edges are ordered with the C-level sort. When
   the graph is dense on few vertices (`n <= 2000`, `m >= 20n`), a heap
   is cheaper than a full sort because Kruskal stops after a few hundred
   pops.
3. **Union-find** — iterative find with path halving and union by size;
   loops are skipped, and the scan stops as soon as `n - 1` edges are
   taken. Two early exits avoid parsing the whole file: `n == 1` answers
   `0`, and `m < n - 1` answers `-1`.

## Local verification

All 7 public examples pass, plus generated graphs mirroring every hidden
test shape (dense, repeated weights, long chain, star, disconnected,
loops and repeated edges, zeros and giants, max-size 50,000 vertices /
100,000 edges). Worst local wall time is ~0.27 s on a 100,000-edge case,
against a 1.05–1.28 s cap per hidden test. Against a plain Kruskal
reference on the same graphs this solver is ~1.4x faster overall
(up to ~2.2x on repeated-weight graphs).

## License

MIT — see [LICENSE](LICENSE).
