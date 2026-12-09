class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        i, j, ans = 0, 1, 0
        while i < n:
            if i >= n - 1: return ans
            k, ma, end = 0, 0, i + nums[i]
            if end >= n - 1: return ans + 1
            # print(f"i={i} j={j} end={end}")
            while j <= end:
                if nums[j] + j > ma:
                    ma = nums[j] + j
                    k = j
                j += 1
            i = k
            ans += 1