class Solution:
    def minCostClimbingStairs(self, c: List[int]) -> int:
        n = len(c)
        f = [0] * n
        f[0] = c[0] 
        f[1] = c[1]
        for i in range(2, n):
            f[i] = min(f[i-1], f[i-2]) + c[i]
        return min(f[n-1], f[n-2])
