class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(len(nums)-1):
            if nums[i] > nums[i+1]:
                nums[i+1] = nums[i]
                return len(nums[0:i+2])
        
        return len(nums)