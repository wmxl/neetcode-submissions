class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        return self.SPFA(times, n, k)

    def SPFA(self, times: list[list[int]], n: int, k: int) -> int:
        d = {}
        e = defaultdict(dict)
        inf = float('inf')
        for time in times:
            e[time[0]][time[1]] = time[2]
        for i in range(1, n+1):
            d[i] = inf
        
        d[k] = 0
        vs = set([k])
        while vs:
            next_vs = set()
            for v in vs:
                for u in e[v]:
                    print(e[v][u], d[v])
                    new_dist = e[v][u] + d[v]
                    if new_dist < d[u]:
                        d[u] = new_dist
                        next_vs.add(u)
            vs = next_vs

        ma = max(d.values())
        return -1 if ma == inf else ma    

                
    def dijkstra(self, times: list[list[int]], n: int, k: int) -> int:
        d = {}
        e = defaultdict(dict)
        inf = 9999999
        for time in times:
            e[time[0]][time[1]] = time
        for i in range(1, n+1):
            d[i] = inf
        
        d[k] = 0
        vs = [(0, k)]
        while vs:
            du, u = heapq.heappop(vs)
            if du > d[u]: continue
            for v in e[u]:
                nd = d[u] + e[u][v][2]
                if nd < d[v]:
                    d[v] = nd
                    heapq.heappush(vs, (d[v], v))
  
        ma = max(d.values())
        return -1 if ma == inf else ma    
