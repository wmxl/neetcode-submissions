class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = {}
        def find(x):
            while parent.get(x, None):
                x = parent[x]
            return x

        def union(x, y):
            x = find(x)
            y = find(y)
            if x == y: return True
            parent[x] = y
            return False

        for e in edges:
            if union(e[0], e[1]):
                return e

        

