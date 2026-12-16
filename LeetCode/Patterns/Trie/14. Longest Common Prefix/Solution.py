class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        s=min(strs, key=len)
        ans=""
        for i in range(len(s)):
            ch=strs[0][i]
            for j in range(1,len(strs)):
                if strs[j][i]!=ch:
                    return ans
            ans+=ch
        return ans