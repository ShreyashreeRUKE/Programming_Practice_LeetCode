class Solution:
    def replaceDigits(self, s: str) -> str:
        arr = list(s)
        res = ""

        for i in range(len(arr)):
            if arr[i].isalpha():
                res += arr[i]
            else:
                c = ord(arr[i-1]) + int(arr[i])
                res += chr(c)
        return res
