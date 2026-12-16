# Strategy

## Problem shape

Each test holds 1–32 directed maps (up to 5,000 nodes, 25,000 roads, 10 hubs
per map; roughly 30,000–80,000 roads per test). For every map the answer is
the number of nodes reachable from any hub and the sum of their shortest
distances. Scoring is CPU time among entries that pass every hidden test,
with a 0.75 s wall cap per test, so the design goal is the least Python-level
work per road.

## Algorithm

One multi-source Dijkstra per map, seeded with all hubs at distance 0 —
never one run per hub. Count and distance sum accumulate when a node is
settled (popped with its final distance), so there is no final scan over all
nodes and unreachable nodes cost nothing.

## Representation choices (benchmarked, not guessed)

- **Parsing:** the whole file is read as bytes and converted with
  `list(map(int, data.split()))`, then walked with an index. No line-by-line
  reading.
- **Adjacency:** a list of per-node lists of packed ints,
  `(weight << 13) | target` (nodes are below 8192). Building it with
  `zip` over the three strided slices of the number list beat an index loop,
  precomputed append methods, tuple edges, and a flat counting-sort array
  layout on synthetic largest-map, chain-with-shortcuts, dense-parallel,
  zero-weight, and grid inputs (roughly 5–20% depending on shape).
- **Heap:** entries packed as `(distance << 13) | node`, so pushes/pops move
  single ints and outdated entries are detected by comparing against the
  distance array. `heappush`/`heappop` come from `_heapq`, the C module
  directly, avoiding the compile cost of the Python `heapq` wrapper on every
  run (the sandbox filesystem is read-only, so imports recompile each run).
- **Seeding:** hubs all sit at distance 0, so `sorted(hubs)` is already a
  valid min-heap — no heapify pass, and no invalid-heap risk from an
  unsorted seed list.
- **Self-loops** are kept in the adjacency: they are only relaxed once their
  node is settled, when they can never beat its distance, so skipping the
  `u != v` check during the build is both safe and faster.
- **Imports** are only `os` and `_heapq`.
- **Determinism:** packed heap entries order ties by node id, and the answer
  (count and sum) is independent of tie order anyway, so repeated runs write
  identical bytes.

## Verification

- All three kit examples (brief, edge cases, practice) match byte-for-byte.
- 3,000 random small multi-map inputs (zero weights, parallel roads,
  self-loops, isolated hubs, weights up to 1,000,000) plus hand-built edge
  cases and a 5,000-node chain with distances past 2^32 all match a
  Bellman-Ford brute force.
- Full subprocess runs (interpreter start included) on a synthetic
  largest-size test (two maps of 5,000 nodes / 25,000 roads / 10 hubs) take
  about 0.09 s wall locally, against the 0.75 s cap; the solve itself is
  about 55 ms of CPU on that input.
