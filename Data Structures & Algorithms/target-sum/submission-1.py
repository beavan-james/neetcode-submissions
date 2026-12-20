class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}

        def backtrack(i, currSum):
            if i >= len(nums):
                if currSum == target:
                    return 1
                else:
                    return 0
            
            if (i, currSum) in dp:
                return dp[(i, currSum)]
            
            dp[(i, currSum)] = backtrack(i+1, currSum - nums[i]) + backtrack(i+1, currSum + nums[i])
            return dp[(i, currSum)]
        return backtrack(0, 0)
