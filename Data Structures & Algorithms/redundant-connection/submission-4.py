class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        degree = defaultdict(int)
        for edge in edges:
            p1 = edge[0]
            p2 = edge[1]
            degree[p1] += 1
            degree[p2] += 1

        go = True
        while go:
            go = False
            for edge in edges.copy():
                p1 = edge[0]
                p2 = edge[1]    
                if degree[p1] == 1 or degree[p2] == 1:
                    go = True
                    edges.remove(edge)
                    degree[p1] -= 1
                    degree[p2] -= 1
                    print(edge)
            
                

        
        return edges[-1]
        

