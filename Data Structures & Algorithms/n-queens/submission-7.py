class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        mat = [['.'] * n for _ in range(n)]
        v = [False] * n
        u = [False] * 2*n
        w = [False] * 2*n
        ans = []
        def dfs(i):
            nonlocal n
            if i == n:
                ma = []
                for i in range(n):
                    ma.append("".join(mat[i]))
                ans.append(ma)
                return
            for j in range(n):
                if v[j]: continue
                if u[i-j+n]: continue
                if w[i+j]: continue
               
                mat[i][j] = "Q"
                v[j] = True
                u[i-j+n] = True
                w[i+j] = True
                dfs(i+1)
                mat[i][j] = '.'
                v[j] = False
                u[i-j+n] = False
                w[i+j] = False

        dfs(0)
        return ans

        