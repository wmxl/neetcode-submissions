class Solution:
    def rotate(self, m: List[List[int]]) -> None:
        vis = set()
        def rot(i, j, n):
            vis.add((i, j))
            ni, nj = j, n - i -1
            t = m[ni][nj]
            m[ni][nj] = m[i][j]
            
            i, j = ni, nj
            vis.add((i, j))
            ni, nj = j, n - i-1
            t2 = m[ni][nj]
            m[ni][nj] = t
            
            i, j = ni, nj
            vis.add((i, j))
            ni, nj = j, n - i-1
            t3 = m[ni][nj]
            m[ni][nj] = t2

            i, j = ni, nj
            vis.add((i, j))
            ni, nj = j, n - i-1
            m[ni][nj] = t3
        
        n = len(m)
        for i in range(n):
            for j in range(n):
                if (i, j) in vis: continue
                rot(i,j,n)
        
                    

        



            
            
