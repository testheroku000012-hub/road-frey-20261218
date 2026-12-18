"""32 Road Networks: fastest Python shortest paths.

Multi-source Dijkstra from all hubs at once (hubs grouped into the
initial frontier), with three frontier shapes chosen per map:

- dense maps (more roads than node pairs): parallel roads collapse
  into a min-edge matrix first, then heap Dijkstra over matrix rows;
- small-weight maps (every road <= 100): nodes are grouped into
  distance buckets, so the heap only ever holds distinct distances;
- everything else: a binary heap of packed integers
  (distance << 13 | node), adjacency packed as (node << 20 | weight).

Input is parsed in one bulk pass. Reads /input/<id>.in and writes
/output/<id>.out; falls back to stdin/stdout when /input is absent
(the public sample check).
"""

import gc
import os
import sys
from _heapq import heappop, heappush

gc.disable()

INF = 1 << 62


def solve(data):
    a = list(map(int, data.split()))
    i = 1
    out = []
    for _ in range(a[0]):
        n, m, s = a[i], a[i + 1], a[i + 2]
        i += 3
        # Spec guarantees distinct hubs; dedupe anyway (s <= 10, free)
        # so a repeated hub can never double-count.
        hubs = list(dict.fromkeys(a[i:i + s]))
        i += s
        s = len(hubs)
        if s == n:
            i += 3 * m
            out.append(f"{n} 0")
            continue
        if m == 0:
            out.append(f"{s} 0")
            continue
        us = a[i:i + 3 * m:3]
        vs = a[i + 1:i + 3 * m:3]
        ws = a[i + 2:i + 3 * m:3]
        i += 3 * m

        dist = [INF] * n
        for h in hubs:
            dist[h] = 0
        cnt = 0
        tot = 0

        if m > n * n:
            # Dense: collapse parallel roads to the cheapest per pair.
            mat = [INF] * (n * n)
            for u, v, w in zip(us, vs, ws):
                k = u * n + v
                if w < mat[k]:
                    mat[k] = w
            heap = list(hubs)
            while heap:
                x = heappop(heap)
                d = x >> 13
                u = x & 8191
                if d != dist[u]:
                    continue
                cnt += 1
                tot += d
                if cnt == n:
                    break
                base = u * n
                for v, w in enumerate(mat[base:base + n]):
                    if w != INF:
                        nd = d + w
                        if nd < dist[v]:
                            dist[v] = nd
                            heappush(heap, (nd << 13) | v)
            out.append(f"{cnt} {tot}")
            continue

        adj = [[] for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            adj[u].append((v << 20) | w)

        # Sampled gate: distance buckets only pay for small weights.
        if max(ws[::97]) <= 100 and max(ws) <= 100:
            buckets = {0: list(hubs)}
            heap = [0]
            while heap and cnt < n:
                d = heappop(heap)
                lst = buckets.pop(d, None)
                if lst is None:
                    continue
                for u in lst:
                    if dist[u] != d:
                        continue
                    cnt += 1
                    tot += d
                    for e in adj[u]:
                        v = e >> 20
                        nd = d + (e & 1048575)
                        if nd < dist[v]:
                            dist[v] = nd
                            b = buckets.get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                heappush(heap, nd)
                            else:
                                b.append(v)
        else:
            heap = list(hubs)
            while heap:
                x = heappop(heap)
                d = x >> 13
                u = x & 8191
                if d != dist[u]:
                    continue
                cnt += 1
                tot += d
                if cnt == n:
                    break
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        out.append(f"{cnt} {tot}")
    return "\n".join(out) + "\n"


def main():
    try:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open("/input/" + name, "rb") as f:
            data = f.read()
        result = solve(data)
        with open("/output/" + name[:-3] + ".out", "w") as f:
            f.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
