class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        # idea ta bujhte parle bolo then procede korbo, na bujhte parleo bolo :)
        
        n = len(nums)
        #Step 1: Find the first deccresing element from the right side 312
        a = n - 2
        while a>=0 and nums[a] >= nums[a+1]:
            a -= 1
        
        #Step 2: If an element is found then, find the next greater elemnt than it
        if a >= 0:
            b = n-1
            while nums[a] >= nums[b]:
                b-=1
            #Step 3: Swap them
            nums[a], nums[b] = nums[b], nums[a]
        
        #Step 4: reverse the string from the position from where the 1st decresing elemnt found
        left = a + 1
        right = n - 1
        
        while left < right:
            nums[left],nums[right] = nums[right], nums[left]
            left +=1
            right -=1
        
        
        
        
        
        
        
        
        
        
        
        
        
        # for i in range(len(nums)-1,0):
        #     if nums[i-1]<nums[i]:
        #         i-=1
        # for j in range(len(nums)-1,i-2,-1):
        #     if nums[j]>nums[i-1]:
        #         nums[j],nums[i-1]=nums[i-1],nums[j]
        #         break
        #     else:
        #         nums=nums.sort()
        #         break
        #     nums[i:]=nums[i:][::-1]
        #     break