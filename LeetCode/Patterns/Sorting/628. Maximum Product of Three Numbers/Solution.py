class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        c1 = nums[-1] * nums[-2] * nums[0]
        c2 = nums[0] * nums[1] * nums[-1]
        c3 = nums[-1] * nums[-2] * nums[-3]
        c4 = nums[0] * nums[1] * nums[2]
        return max(c1,c2,c3,c4)