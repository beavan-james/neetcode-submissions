class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:
        mapmap = {}
        for i in range(len(order)):
            mapmap[order[i]] = i
        print(mapmap)
        if not words or len(words) == 1:
            return True
        prev = words[0]

        def compare(word1, word2):
            l, r = 0, 0
            same = True
            while l < len(word1) and r < len(word2):
                if mapmap[word1[l]] > mapmap[word2[r]]:
                    return False
                if word1[l] != word2[r]:
                    same = False
                    break
                l += 1
                r += 1
            if same and l != len(word1):
                return False
            return True
        
        for i in range(1, len(words)):
            if not compare(prev, words[i]):
                return False
            prev = words[i]
        return True