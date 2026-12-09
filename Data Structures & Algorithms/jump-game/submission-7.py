class Solution:
    def canJump(self, nums: List[int]) -> bool:
        i, j = 0, 1
        while True:
            if i >= len(nums) - 1: return True
            k, ma = 0, 0
            end = i + nums[i]
            print(f"i={i} j={j} end={end}")
            while j <= end:
                if j >= len(nums) - 1: return True
                if nums[j] + j > ma:
                    ma = nums[j] + j 
                    k = j
                j += 1
            if k == 0:
                return False
            i = k
            