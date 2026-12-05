class Solution:
    def climbStairs(self, n: int) -> int:
        f = [0] * 47
        f[1], f[2] = 1, 2
        for i in range(3, 47):
            f[i] = f[i-1] + f[i-2]
        return f[n]
