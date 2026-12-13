class Solution:
    def minDistance(self, s1: str, s2: str) -> int:
        n1, n2 = len(s1), len(s2)
        f = [[-1] * (n2+1) for _ in range(n1+1)]
        def dfs(i, j): 
            if f[i][j] != -1:
                return f[i][j]
            if i == n1:
                return n2 - j
            if j == n2:
                return n1 - i
            if s1[i] == s2[j]:
                res = dfs(i+1, j+1)
            else:
                res = min(dfs(i, j+1), dfs(i+1, j), dfs(i+1, j+1)) + 1
            f[i][j] = res
            return res
        return dfs(0, 0) 