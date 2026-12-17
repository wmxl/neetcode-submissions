class Solution:
    def isHappy(self, n: int) -> bool:
        vis = set()
        while n != 1 and n not in vis:
            vis.add(n)
            s = 0
            while n:
                d = n % 10
                s += d * d
                n //= 10
            n = s
        return n == 1