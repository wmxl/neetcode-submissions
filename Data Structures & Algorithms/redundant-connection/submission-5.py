class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        degree = defaultdict(int)
        s = defaultdict(set)
        for edge in edges:
            p1 = edge[0]
            p2 = edge[1]
            degree[p1] += 1
            degree[p2] += 1
            s[p1].add(p2)
            s[p2].add(p1)

        go = True
        while go:
            go = False
            for p in degree:
                if degree[p] == 1:
                    go = True
                    other = s[p].pop()
                    s[other].remove(p)
                    degree[p] -= 1
                    degree[other] -= 1
        ans = []
        for e in edges:
            p1 = e[0]
            p2 = e[1]
            if degree[p1] == degree[p2] == 2:
                ans = e
        
        return ans
        

