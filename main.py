"""Exact minimum spanning tree total weight (or -1 if disconnected).

Grading I/O: read the only file in /input (<id>.in), write /output/<id>.out.
Stdin/stdout are only a local fallback when /input is absent or empty.
Kruskal: sort edges by exact integer weight, union-find with path halving
and union by size. Weights and the total stay Python ints throughout, so
answers past 2**63 are exact. Pure standard library.
"""

import gc
import sys
from operator import itemgetter
from os import listdir

gc.disable()


def main():
    try:
        names = listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        out = "/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out")
    else:
        data = sys.stdin.buffer.read()
        out = None

    if not data:
        ans = -1
    else:
        nl = data.find(b"\n")
        head = (data[:nl] if nl >= 0 else data).split()
        n = int(head[0])
        m = int(head[1]) if len(head) > 1 else 0
        if n == 1:
            ans = 0
        elif m < n - 1:
            ans = -1
        else:
            if len(data) > 1500000:
                # The C JSON scanner parses a large flat int list faster
                # than split+map(int); its import cost only pays off on
                # large inputs, so import it lazily past this threshold.
                # Input format is exact (single spaces, LF per line, plain
                # decimal), so spaces/newlines become commas safely.
                from json import loads

                body = data[:-1] if data[-1] == 10 else data
                nums = loads(b"[" + body.translate(bytes.maketrans(b" \n", b",,")) + b"]")
            else:
                nums = list(map(int, data.split()))
            edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
            edges.sort(key=itemgetter(0))
            par = list(range(n))
            sz = [1] * n
            total = 0
            taken = 0
            need = n - 1
            ans = -1
            for w, u, v in edges:
                ru = par[u]
                rv = par[v]
                if ru == rv:
                    # Same parent (or a loop): already one component.
                    continue
                if ru != u:
                    while par[ru] != ru:
                        par[u] = par[ru]
                        u = ru
                        ru = par[ru]
                if rv != v:
                    while par[rv] != rv:
                        par[v] = par[rv]
                        v = rv
                        rv = par[rv]
                if ru != rv:
                    if sz[ru] < sz[rv]:
                        ru, rv = rv, ru
                    par[rv] = ru
                    sz[ru] += sz[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        ans = total
                        break

    text = b"%d\n" % ans
    if out is None:
        sys.stdout.buffer.write(text)
    else:
        with open(out, "wb") as f:
            f.write(text)


main()
