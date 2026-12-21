class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort(reverse = True)
        ans = 1
        for i in range(3):
            ans *= nums[i]
        return ans
