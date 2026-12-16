class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(1, n):
            nums[i] = nums[i] ^ nums[i-1]
        a = nums[-1]
        for i in range(n+1):
            a = a ^ i
        return a
            