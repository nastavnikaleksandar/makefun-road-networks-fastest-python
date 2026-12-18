import heapq
import os
from pathlib import Path

_NODE_BITS = 13
_NODE_MASK = (1 << _NODE_BITS) - 1
_INF = 1 << 62


def solve_map(n, m, hubs, edges):
    counts = [0] * (n + 1)
    for u, v, w in edges:
        counts[u + 1] += 1
    for i in range(1, n + 1):
        counts[i] += counts[i - 1]
    offsets = counts
    cursor = offsets[:-1].copy()
    targets = [0] * m
    weights = [0] * m
    for u, v, w in edges:
        pos = cursor[u]
        targets[pos] = v
        weights[pos] = w
        cursor[u] = pos + 1

    dist = [_INF] * n
    heap = list(hubs)
    for hub in hubs:
        dist[hub] = 0
    heapq.heapify(heap)
    while heap:
        packed = heapq.heappop(heap)
        d = packed >> _NODE_BITS
        u = packed & _NODE_MASK
        if d != dist[u]:
            continue
        for i in range(offsets[u], offsets[u + 1]):
            v = targets[i]
            nd = d + weights[i]
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd << _NODE_BITS) | v)

    reachable = 0
    total = 0
    for d in dist:
        if d != _INF:
            reachable += 1
            total += d
    return reachable, total


def solve_bytes(data):
    values = list(map(int, data.split()))
    if not values:
        return b""
    p = 0
    t = values[p]
    p += 1
    answers = []
    for _ in range(t):
        n, m, s = values[p:p + 3]
        p += 3
        hubs = values[p:p + s]
        p += s
        edges = []
        for _ in range(m):
            edges.append((values[p], values[p + 1], values[p + 2]))
            p += 3
        count, total = solve_map(n, m, hubs, edges)
        answers.append(f"{count} {total}")
    if p != len(values):
        raise ValueError("unexpected trailing input")
    return ("\n".join(answers) + "\n").encode("ascii")


def main():
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    files = sorted(input_dir.glob("*.in"))
    if len(files) != 1:
        raise RuntimeError(f"expected exactly one .in file, found {len(files)}")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / (files[0].stem + ".out")).write_bytes(solve_bytes(files[0].read_bytes()))


if __name__ == "__main__":
    main()
