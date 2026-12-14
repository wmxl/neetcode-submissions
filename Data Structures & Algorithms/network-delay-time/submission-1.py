class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        # dijkstra
        d, vis = {}, {}
        e = defaultdict(dict)
        inf = float('inf')
        for time in times:
            e[time[0]][time[1]] = time[2]
        for i in range(1, n+1):
            d[i] = inf
        
        d[k] = 0
        vs = set([k]) 
        while vs:
            u = min(vs, key = lambda v: d[v])
            vis[u] = True
            vs.remove(u)

            for v in e[u]:
                if v in vis: continue
                vs.add(v)
                d[v] = min(d[v], d[u] + e[u][v])
  
        ma = max(d.values())
        return -1 if ma == inf else ma            
    