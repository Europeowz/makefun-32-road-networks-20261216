import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for f in os.listdir(in_dir):
        if f.endswith(".in"):
            name = f
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    nmaps = nums[0]
    i = 1
    out = []
    append_out = out.append

    for _ in range(nmaps):
        n = nums[i]
        m = nums[i + 1]
        s = nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        if s == n:
            # every node is a hub: all reachable at distance 0
            append_out(f"{n} 0")
            i += 3 * m
            continue
        if m == 0:
            append_out(f"{s} 0")
            continue
        e = nums[i:i + 3 * m]
        i += 3 * m

        # ---- build CSR adjacency (counting sort by start node) ----
        # skip self-loops: they can never improve a distance (w >= 0)
        # dedup parallel edges when duplicates are guaranteed (m > n*n):
        # keep only the shortest road per (u, v) pair
        if m > n * n:
            best = {}
            get = best.get
            for k in range(0, 3 * m, 3):
                u = e[k]
                v = e[k + 1]
                if u == v:
                    continue
                w = e[k + 2]
                key = u * n + v
                old = get(key)
                if old is None or w < old:
                    best[key] = w
            items = best.items()
            mm = len(items)
            head = [0] * (n + 1)
            for key in best:
                head[key // n + 1] += 1
            for a in range(n):
                head[a + 1] += head[a]
            tov = [0] * mm
            wv = [0] * mm
            cur = head[:-1][:]
            for key, w in items:
                u = key // n
                p = cur[u]
                cur[u] = p + 1
                tov[p] = key - u * n
                wv[p] = w
            maxw = 0
            for w in wv:
                if w > maxw:
                    maxw = w
        else:
            head = [0] * (n + 1)
            maxw = 0
            for k in range(0, 3 * m, 3):
                u = e[k]
                if u != e[k + 1]:
                    head[u + 1] += 1
                    w = e[k + 2]
                    if w > maxw:
                        maxw = w
            for a in range(n):
                head[a + 1] += head[a]
            mm = head[n]
            tov = [0] * mm
            wv = [0] * mm
            cur = head[:-1][:]
            for k in range(0, 3 * m, 3):
                u = e[k]
                v = e[k + 1]
                if u == v:
                    continue
                p = cur[u]
                cur[u] = p + 1
                tov[p] = v
                wv[p] = e[k + 2]

        if maxw == 0:
            # every road costs 0: reachable = nodes reachable at all
            seen = bytearray(n)
            stack = []
            for h in hubs:
                if not seen[h]:
                    seen[h] = 1
                    stack.append(h)
            cnt = 0
            while stack:
                u = stack.pop()
                cnt += 1
                for p in range(head[u], head[u + 1]):
                    v = tov[p]
                    if not seen[v]:
                        seen[v] = 1
                        stack.append(v)
            append_out(f"{cnt} 0")
            continue

        # ---- multi-source Dijkstra, packed heap entries d*8192+v ----
        dist = [INF] * n
        heap = []
        push = heappush
        for h in hubs:
            dist[h] = 0
            push(heap, h)
        cnt = 0
        total = 0
        pop = heappop
        while heap:
            p = pop(heap)
            d = p >> 13
            v = p & 8191
            if d != dist[v]:
                continue
            cnt += 1
            total += d
            if cnt == n:
                break
            nd_base = d
            for p2 in range(head[v], head[v + 1]):
                to = tov[p2]
                nd = nd_base + wv[p2]
                if nd < dist[to]:
                    dist[to] = nd
                    push(heap, (nd << 13) | to)
        append_out(f"{cnt} {total}")

    out_id = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_id), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


main()
