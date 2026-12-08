class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = 0
        for i in nums:
            total += i
        if total % 2 != 0:
            return False

        target = total // 2

        def backtrack(currSum, i):
            if currSum == target:
                return True
            if currSum > target:
                return
            for x in range(i + 1, len(nums)):
                if backtrack(currSum + nums[x], x):
                    return True
        if backtrack(0, -1):
            return True
        return False

