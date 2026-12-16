class Solution:
    def isPalindrome(self, x: int) -> bool:
        self=0
        if x<0 or (x%10==0 and x!=0):
            return False
        while x>self:
            self=self*10+x%10
            x=x//10
        return x==self or x==self//10
        