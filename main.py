"""Minimum spanning tree solver (Kruskal, exact integer weights).

Reads one graph from the single *.in file in /input (or $MAKEFUN_INPUT_DIR)
and writes the exact MST total weight, or -1 when the graph is not
connected, as one line to <id>.out in /output (or $MAKEFUN_OUTPUT_DIR).

Design: parse the whole file to integers in one C-level pass (bytes split
+ map(int)), order the edges by weight, then run Kruskal's algorithm
with an iterative union-find (path halving, union by size), stopping as
soon as n-1 edges are taken. Edges are ordered with the C-level tuple
sort; when the graph is dense but has few vertices, a heap is cheaper
than a full sort because Kruskal then stops after a few hundred pops.
No network, standard library only.
"""

import heapq
import os
from operator import itemgetter


def _kruskal_sorted(edges, n):
    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    for a, b, w in edges:
        if a == b:
            continue
        ra = a
        while par[ra] != ra:
            par[ra] = par[par[ra]]
            ra = par[ra]
        rb = b
        while par[rb] != rb:
            par[rb] = par[par[rb]]
            rb = par[rb]
        if ra != rb:
            if sz[ra] < sz[rb]:
                ra, rb = rb, ra
            par[rb] = ra
            sz[ra] += sz[rb]
            total += w
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def _kruskal_heap(edges, n):
    # edges: list of (w, u, v) tuples, heapified in place.
    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    pop = heapq.heappop
    while taken < need and edges:
        w, a, b = pop(edges)
        if a == b:
            continue
        ra = a
        while par[ra] != ra:
            par[ra] = par[par[ra]]
            ra = par[ra]
        rb = b
        while par[rb] != rb:
            par[rb] = par[par[rb]]
            rb = par[rb]
        if ra != rb:
            if sz[ra] < sz[rb]:
                ra, rb = rb, ra
            par[rb] = ra
            sz[ra] += sz[rb]
            total += w
            taken += 1
    return total if taken == need else -1


def solve(data):
    # Read just the header first: n == 1 and m < n - 1 are decided without
    # parsing the rest of the file.
    head = data.split(None, 2)
    n = int(head[0])
    if n == 1:
        return 0
    m = int(head[1])
    if m < n - 1:
        return -1

    it = map(int, data.split())
    next(it)
    next(it)
    if n <= 2000 and m >= 20 * n:
        # Dense graph on few vertices: heapify (linear) + pop only until
        # the tree is complete, instead of sorting every edge.
        edges = [(w, u, v) for u, v, w in zip(it, it, it)]
        heapq.heapify(edges)
        return _kruskal_heap(edges, n)
    edges = sorted(zip(it, it, it), key=itemgetter(2))
    return _kruskal_sorted(edges, n)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for cand in os.listdir(in_dir):
        if cand.endswith(".in"):
            name = cand
            break
    if name is None:
        raise SystemExit("no .in file in input dir")
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    out_id = name[:-3]
    with open(os.path.join(out_dir, out_id + ".out"), "wb") as f:
        f.write(str(ans).encode("ascii"))
        f.write(b"\n")


if __name__ == "__main__":
    main()
