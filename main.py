"""Minimum spanning tree blitz solver.

Reads the single graph file in /input and writes the MST total weight
(or -1 when disconnected) to the matching file in /output.

Speed notes (pure standard library, Python 3.13):
- The input is parsed with CPython's C JSON scanner: spaces and newlines
  are translated to commas in one C pass, turning the whole file into a
  flat JSON array of ints. Using _json.make_scanner directly avoids the
  import cost of the json package.
- Sparse graphs use Kruskal: edges are sorted by weight through
  list.sort(key=weights.__getitem__) (no tuple/packed-int construction),
  then a union-find with path halving and union by size scans the order.
- Dense small graphs (n <= 550, m > 20n) use Prim over an adjacency
  matrix of cheapest parallel edges, which avoids sorting ~100k edges;
  the distance update is a list comprehension over one matrix row.
- gc is disabled and file I/O goes through os.read/os.write.
"""

import gc

gc.disable()

from os import O_CREAT, O_RDONLY, O_TRUNC, O_WRONLY, close, listdir, read, write
from os import open as os_open

# Map the two input separators (space, newline) to JSON commas.
_TR = bytes.maketrans(b" \n", b",,")

try:
    from _json import make_scanner

    class _ScannerContext:
        pass

    _ctx = _ScannerContext()
    _ctx.object_hook = None
    _ctx.object_pairs_hook = None
    _ctx.parse_float = float
    _ctx.parse_int = int
    _ctx.parse_constant = float
    _ctx.strict = True
    _ctx.memo = {}
    _scan = make_scanner(_ctx)

    def _parse(data):
        return _scan("[" + data.translate(_TR)[:-1].decode("ascii") + "]", 0)[0]

except ImportError:  # pragma: no cover - _json ships with CPython
    from json import loads

    def _parse(data):
        return loads(b"[" + data.translate(_TR)[:-1] + b"]")


def solve(data):
    nl = data.find(b"\n")
    n, m = map(int, data[:nl].split())
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    flat = _parse(data)
    us = flat[2::3]
    vs = flat[3::3]
    ws = flat[4::3]
    del flat, data

    if n <= 550 and m > 20 * n:
        # Dense: Prim over the cheapest-edge adjacency matrix.
        inf = 1 << 62  # above every legal weight (< 2**62)
        rows = [[inf] * n for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            row_u = rows[u]
            if w < row_u[v]:
                row_u[v] = w
                rows[v][u] = w
        dist = [inf] * n
        dist[0] = 0
        total = 0
        used = []
        for _ in range(n):
            best = min(dist)
            if best >= inf:
                return -1
            u = dist.index(best)
            total += best
            used.append(u)
            row = rows[u]
            dist = [x if x < y else y for x, y in zip(dist, row)]
            for x in used:
                dist[x] = inf
        return total

    # Sparse: Kruskal with union-find (path halving, union by size).
    order = list(range(m))
    order.sort(key=ws.__getitem__)
    parent = list(range(n))
    size = [1] * n
    need = n - 1
    total = 0
    taken = 0
    for i in order:
        ru = us[i]
        rv = vs[i]
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    name = listdir("/input")[0]
    fd = os_open("/input/" + name, O_RDONLY)
    data = read(fd, 1 << 23)
    if len(data) == 1 << 23:  # larger than the spec maximum; keep reading
        parts = [data]
        while True:
            chunk = read(fd, 1 << 23)
            if not chunk:
                break
            parts.append(chunk)
        data = b"".join(parts)
    close(fd)
    ans = solve(data)
    out = "/output/" + name[:-3] + ".out"
    try:
        fd = os_open(out, O_WRONLY | O_CREAT | O_TRUNC, 0o644)
    except FileNotFoundError:
        from os import makedirs

        makedirs("/output", exist_ok=True)
        fd = os_open(out, O_WRONLY | O_CREAT | O_TRUNC, 0o644)
    write(fd, str(ans).encode() + b"\n")
    close(fd)


main()
