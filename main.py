import gc
import heapq
import json
import os

gc.disable()


def kruskal(edges, n):
    """Total weight of the MST over packed edges sorted by weight,
    or -1 when they do not connect all n vertices."""
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        # Find with path halving, inlined for both endpoints.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


name = os.listdir('/input')[0]
with open('/input/' + name, 'rb') as f:
    data = f.read()

# Header first: cheap exits before paying for a full parse.
nl = data.find(b'\n')
head = data[:nl].split()
n = int(head[0])
m = int(head[1])

if n == 1:
    ans = 0
elif m < n - 1:
    ans = -1
else:
    # The input is plain decimal integers separated by single spaces and
    # newlines, so it is a JSON array once the separators become commas;
    # the C scanner parses big weights far faster than int() per token.
    nums = json.loads(b'[' + data.replace(b' ', b',')
                      .replace(b'\n', b',')[:-1] + b']')
    it = iter(nums)
    next(it)
    next(it)
    # Pack each edge into one int: weight in the high bits, then u, then v
    # (n <= 50000 < 2**16), so a plain int sort orders edges by weight.
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(it, it, it) if u != v]
    need = n - 1
    if len(edges) > 6 * need:
        # Dense graph: Kruskal finishes inside the lightest few edges, so
        # select that prefix instead of sorting everything.  Every edge
        # left out weighs at least as much as every edge kept, so a tree
        # completed inside the prefix is a minimum spanning tree; if the
        # prefix does not connect the graph, fall back to the full sort.
        k = 4 * need
        if k < 1024:
            k = 1024
        ans = kruskal(sorted(heapq.nsmallest(k, edges)), n)
        if ans < 0:
            edges.sort()
            ans = kruskal(edges, n)
    else:
        edges.sort()
        ans = kruskal(edges, n)

out = os.open('/output/' + name[:-3] + '.out',
              os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.write(out, str(ans).encode())
os.close(out)
os._exit(0)
