class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        temp = [-1 for _ in range(len(nums))]
        for i in range(len(nums)):
            shift = (i+k) % len(nums)
            temp[shift] = nums[i]
        for i in range(len(temp)):
            nums[i] = temp[i]
        