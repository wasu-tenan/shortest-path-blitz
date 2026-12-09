#!/usr/bin/env python3
"""Shortest Path Blitz — single-source shortest path queries.

Reads one case and writes one answer per query: the exact minimum total
weight of a directed path from s to t, or -1 when t cannot be reached.

Method: Dijkstra's algorithm with a binary heap, run once per distinct
query source, stopping as soon as every target asked from that source is
settled.  Queries that share a source share one search, so the work is
bounded by the number of distinct sources, not the number of queries.

All arithmetic uses Python integers, never floats: path totals on the
hidden tests can pass 2**53, where a float would round the answer.

Input / output: one case is read from the path given as the first
argument, else from $MAKEFUN_INPUT_DIR/<id>.in (default /input/<id>.in);
answers go to the path given as the second argument, else to
$MAKEFUN_OUTPUT_DIR/<id>.out (default /output/<id>.out).  Standard input
and output are never used.
"""

import os
import sys
from heapq import heappop, heappush

INF = 10 ** 18


def resolve_paths(argv):
    """Return the (input_path, output_path) pair for this run."""
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if len(argv) >= 2:
        in_path = argv[1]
    elif os.path.isfile(in_dir):
        in_path = in_dir
    else:
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
        in_path = os.path.join(in_dir, names[0])
    if len(argv) >= 3:
        out_path = argv[2]
    else:
        stem = os.path.basename(in_path)
        if stem.endswith(".in"):
            stem = stem[:-3]
        out_path = os.path.join(out_dir, stem + ".out")
    return in_path, out_path


def solve(nums):
    """Answer every query in the parsed integer stream."""
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        adj[nums[idx]].append((nums[idx + 1], nums[idx + 2]))
        idx += 3

    # Group the queries by source; each query keeps its input position
    # so the answers come out in the input's order.
    by_source = {}
    for i in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        group = by_source.get(s)
        if group is None:
            by_source[s] = [(t, i)]
        else:
            group.append((t, i))

    answers = ["-1"] * q

    if m == 0:
        # No edges: only a query from a node to itself is reachable.
        for s, group in by_source.items():
            for t, i in group:
                if t == s:
                    answers[i] = "0"
        return answers

    dist = [INF] * n
    push = heappush
    pop = heappop
    for s, group in by_source.items():
        # Distinct targets of this source and the query slots each needs.
        slots = {}
        for t, i in group:
            first = slots.get(t)
            if first is None:
                slots[t] = [i]
            else:
                first.append(i)
        remaining = set(slots)

        touched = [s]
        dist[s] = 0
        heap = [(0, s)]
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if u in remaining:
                remaining.discard(u)
                for i in slots[u]:
                    answers[i] = str(d)
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for u in touched:
            dist[u] = INF

    return answers


def main():
    in_path, out_path = resolve_paths(sys.argv)
    with open(in_path, "rb") as f:
        data = f.read()
    answers = solve(list(map(int, data.split())))
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(("\n".join(answers) + "\n").encode("ascii"))


if __name__ == "__main__":
    main()
