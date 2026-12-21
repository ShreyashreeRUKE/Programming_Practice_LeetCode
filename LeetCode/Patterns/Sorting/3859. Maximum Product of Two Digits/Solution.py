class Solution:
    def maxProduct(self, n: int) -> int:
        num = n
        ans = []
        res = 1
        while num > 0:
            r = num%10
            ans.append(r)
            num = num//10
        ans.sort(reverse = True)
        for i in range(2):
            res *= ans[i]
        return res