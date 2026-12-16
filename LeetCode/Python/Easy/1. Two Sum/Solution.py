class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen={}
        for i in range(len(nums)):
            m = target-nums[i]
            if m in seen:
                return [seen[m],i]
            seen[nums[i]]=i