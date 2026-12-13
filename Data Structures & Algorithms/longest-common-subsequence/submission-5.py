class Solution:
    def longestCommonSubsequence(self, s1: str, s2: str) -> int:
        n1, n2 = len(s1), len(s2)
        f = [[-1] * (n2+1) for _ in range(n1+1)]
        
        # def dfs(i, j): 
        #     if f[i][j] != -1:
        #         return f[i][j]
        #     if i == n1 or j == n2:
        #         return 0
        #     if s1[i] == s2[j]:
        #         res = 1 + dfs(i+1, j+1)
        #     else:
        #         res = max(dfs(i, j+1), dfs(i+1, j))
        #     f[i][j] = res
        #     return res
        for i in range(n1+1):
            f[i][n2] = 0
        for j in range(n2+1):
            f[n1][j] = 0
        for i in range(n1-1, -1, -1):
            for j in range(n2-1, -1, -1):
                f[i][j] = f[i+1][j+1] + 1 if s1[i] == s2[j] else max(f[i+1][j], f[i][j+1]) 
 
        return f[0][0]