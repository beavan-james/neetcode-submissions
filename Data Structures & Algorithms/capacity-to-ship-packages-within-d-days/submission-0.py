class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = 0, 0
        for i in weights:
            l = max(l, i)
            r += i
        minweight = math.inf

        def testCapacity(capacity):
            numGroups = 1
            currSum = 0
            for i in weights:
                if (currSum + i) > capacity:
                    currSum = i
                    numGroups += 1
                    if numGroups > days:
                        return False
                else:
                    currSum += i
            return True

        while l <= r:
            mid = (l + r) // 2
            if testCapacity(mid):
                minweight = min(minweight, mid)
                r = mid - 1
            else:
                l = mid + 1
        return minweight