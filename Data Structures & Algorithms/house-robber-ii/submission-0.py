class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]

        nums1 = nums[1:n]
        nums2 = nums[0:n-1]

        def cal(c):
            n = len(c)
            if n == 1:
                return c[0]
            f = [0] * n
            f[0] = c[0] 
            f[1] = max(c[1], f[0])
            for i in range(2, n):
                f[i] = max(f[i-1], f[i-2] + c[i])
            return max(f[n-1], f[n-2])
        return max(cal(nums1), cal(nums2))