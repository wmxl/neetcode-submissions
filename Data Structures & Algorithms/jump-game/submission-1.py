class Solution:
    def canJump(self, nums: List[int]) -> bool:
        i = 0
        while True:
            if i >= len(nums) - 1: return True
            k, ma = 0, 0
            for j in range(nums[i]):
                if i + j+1 >= len(nums) - 1: return True
                if nums[i + j+1] + j+1 > ma:
                    ma = nums[i + j+1] + j+1
                    k = j+1
            if k == 0:
                return False
            i += k
            