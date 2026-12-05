class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        f = {0:0}
        nf = [0]
        coins.sort(reverse = True)
        while True:
            need_scan = nf
            print(need_scan)
            if not need_scan: break
            nf = []
            for c in coins:
                for key in need_scan:
                    newkey = key + c
                    if newkey <= amount and newkey not in f: 
                        f[newkey] = f[key] + 1
                        nf.append(newkey)
                        
        if amount in f: return f[amount]
        else: return -1
