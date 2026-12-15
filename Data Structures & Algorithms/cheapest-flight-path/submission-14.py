class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        inf = float('inf')
        d = {}
        n = len(flights)
        e = defaultdict(dict)
        for f in flights:
            e[f[0]][f[1]] = f[2]
        for i in range(n+1):
            d[i] = inf

        vs = set([src])
        d[src] = 0
        cnt = 0
        while vs and cnt <= k:
            next_vs = set()
            next_d = {}
            for key in d:
                next_d[key] = d[key]
            for v in vs:
                for u in e[v]:
                    # print(d[v], e[v][u])
                    new_dist = d[v] + e[v][u]
                    if new_dist < next_d[u]:
                        next_d[u] = new_dist
                        next_vs.add(u)
            # print(next_d)
            d = next_d
            vs = next_vs
            cnt += 1
        return -1 if d[dst] == inf else d[dst]
