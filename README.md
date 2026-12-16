[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/honoka-citle/road-networks-shortest-paths/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/honoka-citle/road-networks-shortest-paths/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks: Fastest Python Shortest Paths

Entry for the make.fun bounty
[32 Road Networks: Fastest Python Shortest Paths](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5).

For each of up to 32 directed road maps, the program finds the shortest
distances from the map's dispatch hubs (one multi-source Dijkstra per map)
and writes the number of reachable nodes and the sum of their distances.
Edges and heap entries are packed into single integers, parsing is one
`map(int, data.split())` pass, and the heap comes from the C `_heapq`
module — see [STRATEGY.md](STRATEGY.md) for the benchmarked details.

## Run

The program reads the single `.in` file in `MAKEFUN_INPUT_DIR`
(fallback `/input`) and writes the matching `.out` file to
`MAKEFUN_OUTPUT_DIR` (fallback `/output`):

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

Python 3.13, standard library only.
