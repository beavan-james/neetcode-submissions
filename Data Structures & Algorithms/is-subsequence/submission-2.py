class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        l = 0
        sub = s
        main = t
        if len(s) > len(t):
            return False
        for i in main:
            if l == len(s):
                return True
            if i == s[l]:
                l += 1
        if l == len(s):
            return True
        return False