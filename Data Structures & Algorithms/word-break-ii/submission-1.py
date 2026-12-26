class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        res = []
        length = len(s)
        # each stage add trailing space then trim at end

        dictionary = set()
        for i in wordDict:
            dictionary.add(i)

        def dfs(i, string):
            if i >= length:
                res.append(string.strip())
                return

            for j in range(i, length):
                if s[i:j + 1] in dictionary:
                    dfs(j + 1, string + " " + s[i:j + 1])
        dfs(0, "")
        return res