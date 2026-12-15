class Solution:
    def minCostConnectPoints(self, p: List[List[int]]) -> int:
        return self.prim(p)

    def calc(self, i, j):
            x1, y1 = i[0], i[1]
            x2, y2 = j[0], j[1]
            x = x1 - x2 if x1 > x2 else x2 - x1
            y = y1 - y2 if y1 > y2 else y2 - y1
            return x + y

    def prim(self, p: List[List[int]]) -> int:
        n, inf, s = len(p), float('inf'), 0
        d = {}
        for i in range(n):
            d[i] = self.calc(p[0], p[i])
        
        while True:
            u = min(d, key=lambda x: d[x] if d[x] != 0 else inf)
            if d[u] == 0: break
            s += d[u]
            for i in range(n):
                if d[i] == 0: continue
                d[i] = min(d[i], self.calc(p[u], p[i]))
        return s

        
        
        