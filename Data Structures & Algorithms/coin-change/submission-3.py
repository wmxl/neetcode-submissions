class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        sys.setrecursionlimit(5000)

        f = {0:0}
        for c in coins:
            f[c] = 1

        def dfs(amount):
            print(f"dfs {amount}")
            if amount in f: return f[amount]
            ans = -1
            for c in coins:
                if amount - c >= 0:
                    res = dfs(amount - c)
                    if res != -1:
                        if ans == -1:
                            ans = res + 1
                        else:
                            ans = min(ans, res + 1)
            f[amount] = ans
            return ans

        return dfs(amount)