import random
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main


def reference(n, hubs, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
    inf = 10**100
    dist = [inf] * n
    import heapq
    q = []
    for h in hubs:
        dist[h] = 0
        heapq.heappush(q, (0, h))
    while q:
        d, u = heapq.heappop(q)
        if d != dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(q, (nd, v))
    vals = [d for d in dist if d != inf]
    return len(vals), sum(vals)


class AlgorithmTests(unittest.TestCase):
    def check(self, n, hubs, edges):
        self.assertEqual(main.solve_map(n, len(edges), hubs, edges),
                         reference(n, hubs, edges))

    def test_official_sample(self):
        kit = Path(__file__).parents[4] / "tooling/makefun-road-networks-kit/unpacked/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5-kit"
        inp = (kit / "examples/input/ex1-brief.in").read_bytes()
        expected = (kit / "examples/reference/ex1-brief.out").read_bytes()
        self.assertEqual(main.solve_bytes(inp), expected)

    def test_zero_cycles_parallel_edges_and_self_loops(self):
        self.check(5, [0], [(0, 0, 0), (0, 1, 9), (0, 1, 2),
                            (1, 2, 0), (2, 1, 0), (2, 2, 4)])

    def test_directed_unreachable_and_multiple_hubs(self):
        self.check(7, [0, 4], [(0, 1, 3), (1, 2, 4), (2, 0, 1),
                              (3, 4, 2), (4, 5, 0)])

    def test_large_distances(self):
        self.check(5, [0], [(0, 1, 1_000_000), (1, 2, 1_000_000),
                            (2, 3, 1_000_000), (3, 4, 1_000_000)])

    def test_all_hubs_and_no_edges(self):
        self.check(4, [0, 1, 2, 3], [])

    def test_32_maps(self):
        cases = []
        for i in range(32):
            n = i + 1
            hubs = [0]
            edges = [(j, j + 1, j % 5) for j in range(n - 1)]
            cases.append((n, hubs, edges))
        flat = [str(len(cases))]
        expected = []
        for n, hubs, edges in cases:
            flat.append(f"{n} {len(edges)} {len(hubs)}")
            flat.append(" ".join(map(str, hubs)))
            flat.extend(f"{u} {v} {w}" for u, v, w in edges)
            expected.append("%d %d" % reference(n, hubs, edges))
        self.assertEqual(main.solve_bytes("\n".join(flat).encode()),
                         ("\n".join(expected) + "\n").encode())

    def test_random_differential_150_maps(self):
        rng = random.Random(20261217)
        for _ in range(150):
            n = rng.randint(1, 90)
            m = rng.randint(0, min(500, n * n + 50))
            s = rng.randint(1, min(10, n))
            hubs = rng.sample(range(n), s)
            edges = [(rng.randrange(n), rng.randrange(n), rng.randrange(1_000_001))
                     for _ in range(m)]
            self.check(n, hubs, edges)


class FileProtocolTests(unittest.TestCase):
    def test_reads_input_directory_and_writes_output_file(self):
        kit = Path(__file__).parents[4] / "tooling/makefun-road-networks-kit/unpacked/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5-kit"
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            inp = root / "in"
            out = root / "out"
            inp.mkdir()
            (inp / "case.in").write_bytes((kit / "examples/input/ex1-brief.in").read_bytes())
            with patch.dict("os.environ", {"MAKEFUN_INPUT_DIR": str(inp),
                                           "MAKEFUN_OUTPUT_DIR": str(out)}):
                main.main()
            self.assertEqual((out / "case.out").read_bytes(),
                             (kit / "examples/reference/ex1-brief.out").read_bytes())


if __name__ == "__main__":
    unittest.main()
