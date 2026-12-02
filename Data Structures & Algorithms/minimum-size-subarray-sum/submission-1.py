class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l, r = 0, 0
        mySum = 0
        curr = 0
        minLength = math.inf
        while l <= r and r <= len(nums):
            if mySum >= target:
                minLength = min(minLength, curr)
                curr -= 1
                mySum -= nums[l]
                l += 1
            else:
                if r >= len(nums):
                    break
                mySum += nums[r]
                r += 1
                curr += 1
            print(mySum, curr, l, r)
        if math.isinf(minLength):
            return 0
        return minLength