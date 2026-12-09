class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        n = len(gas)
        a = []
        for i in range(n):
            a.append(gas[i] - cost[i])
        s = 0
        start, end = 0, n - 1
        i = 0
        k = 0
        while True:
            if k > 2 * n + 5: return -1
            s += a[i]
            if i == end and s >= 0:
                return start
            # print(f"i:{i},a[i]:{a[i]} s:{s}")
            if s < 0:
                s = 0
                start = (i + 1) % n
                end = i
                # print(f"start:{start} end:{end}")
            i += 1
            i %= n
            k += 1
        
                
            