class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        first, last = {}, {}
        n = len(s)
        for i in range(n):
            c = s[i]
            if c not in first:
                first[c] = i
        for i in range(n-1, -1, -1):
            c = s[i]
            if c not in last:
                last[c] = i
        ans = []
        i = 0
        while i < n:
            c = s[i] 
            start = first[c]
            end = last[c]
            while i <= end:
                c = s[i]
                if last[c] > end:
                    end = last[c]
                i += 1
            ans.append(end - start + 1)
        return ans

        