class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = [True] * len(s)
        myset = set()

        for i in wordDict:
            myset.add(i)
        
        def recurse(index, parentIndex, currString):
            if index >= len(s):
                if currString == "":
                    return True

            for i in range(index, len(s)):
                currString += s[i]
                if currString in myset:
                    if memo[index] != False:
                        if recurse(i + 1, index, ""):
                            return True
            memo[index] = False
        if recurse(0, 0, ""):
            return True
        else:
            return False

