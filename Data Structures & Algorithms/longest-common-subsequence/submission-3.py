class Solution:
    def longestCommonSubsequence(self, s1: str, s2: str) -> int:
        n1, n2 = len(s1), len(s2)
        f = [[-1] * (n2+1) for _ in range(n1+1)]
        
        def dfs(i, j): 
            if f[i][j] != -1:
                return f[i][j]
            if i == n1 or j == n2:
                return 0
            if s1[i] == s2[j]:
                res = 1 + dfs(i+1, j+1)
            else:
                res = max(dfs(i, j+1), dfs(i+1, j))
            f[i][j] = res
            return res
        
        return dfs(0, 0)