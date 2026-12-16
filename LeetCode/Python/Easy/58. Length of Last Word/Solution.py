class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s = s.rstrip()
        for i in range(len(s)-1,-1,-1):
            if s[i] == " ":
                a = s[i+1:len(s)]
                ans = len(a)
                break
            else:
                ans = len(s)
        return ans
        