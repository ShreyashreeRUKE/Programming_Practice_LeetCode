class Solution:
    def maxProduct(self, n: int) -> int:
        num = n
        ans = []
        while num > 0:
            r = num%10
            ans *= r
            num = num//10
        return ans

