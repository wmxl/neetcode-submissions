class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        f = {0:0}
        for i in range(1, amount+1):
            for c in coins:
                if i >= c:
                    if i-c in f:
                        if i in f:
                            f[i] = min(f[i], f[i-c] + 1)
                        else:
                            f[i] = f[i-c] + 1
        if amount in f: return f[amount]
        else: return -1