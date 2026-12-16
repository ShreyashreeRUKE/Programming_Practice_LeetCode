class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        dict={'(':')','{':'}','[':']'}
        for i in s:
            if i in dict:
                stack.append(i)
            else:
                if not stack or dict[stack[-1]] != i:
                    return False
                else:
                    stack.pop()
        return stack==[]
