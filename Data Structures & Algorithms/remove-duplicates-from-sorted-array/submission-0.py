class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        myset = set()
        index = 0
        i = 0
        for i in nums:
            if i not in myset:
                myset.add(i)
                nums[index] = i
                index += 1
        return len(myset)