class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        mat = ["".join(['.'] * n) for _ in range(n)]
        v = [False] * n
        u = [False] * 2*n
        w = [False] * 2*n
        ans = []
        def dfs(i):
            nonlocal n
            if i == n:
                ans.append(mat[:])
                return
            for j in range(n):
                if v[j]: continue
                if u[i-j+n]: continue
                if w[i+j]: continue

                chars = list(mat[i])
                chars[j] = 'Q'
                mat[i] = "".join(chars)

                v[j] = True
                u[i-j+n] = True
                w[i+j] = True
                dfs(i+1)

                chars = list(mat[i])
                chars[j] = '.'
                mat[i] = "".join(chars)

                v[j] = False
                u[i-j+n] = False
                w[i+j] = False

        dfs(0)
        return ans

        