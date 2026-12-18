#!/usr/bin/env python3
"""Multi-source Dijkstra over weighted directed road networks.

Reads T maps; for each, given N M S, S hub indices, and M directed
roads u v w, reports how many nodes are reachable from the nearest
hub and the sum of shortest distances from the nearest hub.
"""
import sys
import os
import heapq
import glob


def solve_bytes(data):
    # Fast path: split bytes once, convert with map (C-speed loop),
    # then walk the flat list by index -- no iterator/next() overhead.
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 0
    t = nums[pos]; pos += 1
    out_lines = []
    append = out_lines.append
    heappush = heapq.heappush
    heappop = heapq.heappop
    INF = 1 << 62
    for _ in range(t):
        if pos + 2 >= len(nums):
            break
        n = nums[pos]; m = nums[pos + 1]; s = nums[pos + 2]; pos += 3
        hubs = nums[pos:pos + s]; pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            u = nums[pos]; v = nums[pos + 1]; w = nums[pos + 2]; pos += 3
            if 0 <= u < n and 0 <= v < n:
                adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if 0 <= h < n and dist[h]:
                dist[h] = 0
                heappush(heap, (0, h))
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        reachable = 0
        total = 0
        for d in dist:
            if d != INF:
                reachable += 1
                total += d
        append(f"{reachable} {total}")
    return "\n".join(out_lines) + ("\n" if out_lines else "")


def main():
    in_files = sorted(glob.glob("/input/*.in"))
    if in_files:
        path = in_files[0]
        with open(path, "rb") as f:
            data = f.read()
        result = solve_bytes(data)
        os.makedirs("/output", exist_ok=True)
        base = os.path.splitext(os.path.basename(path))[0]
        with open(os.path.join("/output", base + ".out"), "w") as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        sys.stdout.write(solve_bytes(data))


if __name__ == "__main__":
    main()
