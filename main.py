import os
from heapq import heappush, heappop

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    fname = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            fname = name
            break
    if fname is None:
        return
    with open(os.path.join(in_dir, fname), "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    n, m, q = nums[0], nums[1], nums[2]
    ebase = 3
    eend = 3 + 3 * m
    us = nums[ebase:eend:3]
    vs = nums[ebase + 1:eend:3]
    ws = nums[ebase + 2:eend:3]

    # Flat CSR adjacency: head[u]..head[u+1] indexes into to/wt.
    deg = [0] * n
    for u in us:
        deg[u] += 1
    head = [0] * (n + 1)
    for i in range(n):
        head[i + 1] = head[i] + deg[i]
    to = [0] * m
    wt = [0] * m
    cur = head[:-1][:]
    for u, v, w in zip(us, vs, ws):
        p = cur[u]
        cur[u] = p + 1
        to[p] = v
        wt[p] = w

    # Group queries by source, then by target (dedups repeated pairs).
    by_src = {}
    for qi, (s, t) in enumerate(zip(nums[eend::2], nums[eend + 1::2])):
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [INF] * n
    want = bytearray(n)
    push = heappush
    pop = heappop

    for s, tg in by_src.items():
        same = tg.pop(s, None)
        if same is not None:
            for qi in same:
                ans[qi] = 0
        if not tg:
            continue
        if head[s] == head[s + 1]:
            continue
        for t in tg:
            want[t] = 1
        rem = len(tg)
        dist[s] = 0
        touched = [s]
        heap = [(0, s)]
        while heap:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if want[u]:
                want[u] = 0
                rem -= 1
                if rem == 0:
                    break
            for ei in range(head[u], head[u + 1]):
                v = to[ei]
                nd = du + wt[ei]
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, qlist in tg.items():
            want[t] = 0
            d = dist[t]
            a = -1 if d == INF else d
            for qi in qlist:
                ans[qi] = a
        for v in touched:
            dist[v] = INF

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(out_dir, fname[:-3] + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
