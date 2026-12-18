class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(i):
            if i == len(nums):
                res.append(nums.copy())
                return
    
            seen = set()
            for j in range(i, len(nums)):
                if nums[j] in seen:
                    continue
                seen.add(nums[j])
        
                nums[i], nums[j] = nums[j], nums[i]  # Choose
                backtrack(i + 1)                     # Explore
                nums[i], nums[j] = nums[j], nums[i]  # Un-choose right away


        nums.sort()
        backtrack(0)
        return res