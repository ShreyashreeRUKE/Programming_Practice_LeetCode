class Solution:
    def numEquivDominoPairs(self, dominoes: list[list[int]]) -> int:
        map = [0] * 100
        c = 0
        
        for a, b in dominoes:
            k = (a * 10 + b) if a<=b else (b * 10 + a)
            c += map[k]
            map[k] += 1
            
        return c