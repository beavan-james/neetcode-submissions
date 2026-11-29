class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        mystr = ""
        l1, l2 = 0, 0 
        while l1 < len(word1) and l2 < len(word2):
            mystr += word1[l1]
            mystr += word2[l2]
            l1 += 1
            l2 += 1
        if l1 < len(word1):
            mystr += word1[l1:]
        if l2 < len(word2):
            mystr += word2[l2:]
        return mystr