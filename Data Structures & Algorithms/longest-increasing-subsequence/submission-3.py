class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        f = {}
        for i in range(n):
            f[i] = 1
        ans = 1
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    f[i] = max(f[i], f[j] + 1)
                    ans = max(ans, f[i])
        print(f)
        return ans
        
            
        
            
        