"""32 Road Networks: multi-source Dijkstra per map, tuned for CPU time.

Reads the single .in file in MAKEFUN_INPUT_DIR (fallback /input) and writes
one "reachable_count distance_sum" line per map to the matching .out file in
MAKEFUN_OUTPUT_DIR (fallback /output).
"""
import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    nums = list(map(int, data.split()))
    out = []
    i = 1
    for _ in range(nums[0]):
        n = nums[i]
        m = nums[i + 1]
        s = nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        # Adjacency as packed ints: (weight << 13) | target, node < 8192.
        # Self-loops are kept: relaxed only once their node is settled, when
        # they can never beat its distance.
        adj = [[] for _ in range(n)]
        end = i + 3 * m
        for u, v, w in zip(nums[i:end:3], nums[i + 1:end:3], nums[i + 2:end:3]):
            adj[u].append((w << 13) | v)
        i = end
        dist = [INF] * n
        for h in hubs:
            dist[h] = 0
        # Packed heap entries (distance << 13) | node; hubs sit at distance
        # 0, and a sorted list is already a valid min-heap.
        heap = sorted(hubs)
        count = 0
        total = 0
        push = heappush
        pop = heappop
        while heap:
            entry = pop(heap)
            d = entry >> 13
            u = entry & 8191
            if d != dist[u]:
                continue  # outdated entry; u already settled shorter
            count += 1
            total += d
            for p in adj[u]:
                nd = d + (p >> 13)
                v = p & 8191
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append("%d %d" % (count, total))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    result = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()
