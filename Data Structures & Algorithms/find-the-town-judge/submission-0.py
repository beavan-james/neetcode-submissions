class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        pTrust = {}
        iTrust = {}
        for i in range(1, n+1):
            pTrust[i] = 0
            iTrust[i] = 0
        for i in trust:
            pTrust[i[1]] += 1
            iTrust[i[0]] += 1
        
        for i in range(1, n+1):
            if pTrust[i] == (n-1):
                if iTrust[i] == 0:
                    return i
        return -1

