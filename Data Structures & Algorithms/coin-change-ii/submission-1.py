class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        maxc = max(coins)
        n, m = len(coins), amount + 1 + maxc
        f = [0] * m

        # f[s][i] = f[s][i + 1] + f[s + coin[i]][i]

        for i in range(n + 1):
            f[amount] = 1
        
        for i in range(n -1, -1, -1):
            c = amount - 1
            while c >= 0:
                f[c] = f[c] + f[c + coins[i]]
                c -= 1
        return f[0]


