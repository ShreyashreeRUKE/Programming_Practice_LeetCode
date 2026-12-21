class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums.sort(reverse = True)
        for i in range(1):
            res = (nums[i]-1)*(nums[i+1]-1)
        return res