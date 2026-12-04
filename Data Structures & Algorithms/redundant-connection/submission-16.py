class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = {}
        size = {}
        def find(x):
            if x in parent:
                parent[x] = find(parent[x])
                return parent[x]

            if x not in size:
                size[x] = 1
            return x

        def union(x, y):
            x = find(x)
            y = find(y)
            if x == y: return True
            if size[x] > size[y]:
                x, y = y, x
            parent[x] = y
            size[y] += size[x]
            return False

        for e in edges:
            if union(e[0], e[1]):
                return e

        

