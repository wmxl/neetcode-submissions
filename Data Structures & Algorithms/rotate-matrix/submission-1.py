class Solution:
    def rotate(self, m: List[List[int]]) -> None:
        def rot(i, j, n):
            ni, nj = j, n - i -1
            t = m[ni][nj]
            m[ni][nj] = m[i][j]
            
            i, j = ni, nj
            ni, nj = j, n - i-1
            t2 = m[ni][nj]
            m[ni][nj] = t
            
            i, j = ni, nj
            ni, nj = j, n - i-1
            t3 = m[ni][nj]
            m[ni][nj] = t2

            i, j = ni, nj
            ni, nj = j, n - i-1
            m[ni][nj] = t3
        
        n = len(m)
        for i in range(n - 1):
            for j in range(i, n - 1 - i):
                rot(i,j,n)  
        
       
