class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        p = points
        # points from 0 to n-1
        def calc(i, j):
            x1, y1 = i[0], i[1]
            x2, y2 = j[0], j[1]
            x = x1 - x2 if x1 > x2 else x2 - x1
            y = y1 - y2 if y1 > y2 else y2 - y1
            return x + y

        n, inf = len(points), float('inf')
        e = [[inf] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j: e[i][j] = 0
        d = {}
        s = 0
        for i in range(n):
            d[i] = calc(p[0], p[i])
        
        while True:
            u = min(d, key=lambda x: d[x] if d[x] != 0 else inf)
            if d[u] == 0: break
            s += d[u]
            for i in range(n):
                if d[i] == 0: continue
                d[i] = min(d[i], calc(p[u], p[i]))
        return s

        
        
        