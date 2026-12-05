class Solution:
    def rob(self, c: List[int]) -> int:
        n = len(c)
        if n == 1:
            return c[0]
        f = [0] * n
        f[0] = c[0] 
        f[1] = max(c[1], f[0])
        for i in range(2, n):
            f[i] = max(f[i-1], f[i-2] + c[i])
        return max(f[n-1], f[n-2])