class Solution:
    def canPartition(self, a: List[int]) -> bool:
        sys.setrecursionlimit(5000)
        su = sum(a)
        if su % 2 != 0: return False
        target = su // 2
        s = 0
        f = defaultdict(dict)
        def dfs(s, i):
            if s in f and i in f[s]:
                return f[s][i]
            nonlocal target
            if i == len(a):
                if s == target: 
                    ans = True
                else: 
                    ans = False
                f[s][i] = ans
                return ans

            res1 = dfs(s, i + 1)
            res2 = dfs(s + a[i], i + 1)
            if res1 or res2:
                f[s][i] = True
                return True
            else: 
                f[s][i] = False
                return False

        return dfs(0, 0)


        