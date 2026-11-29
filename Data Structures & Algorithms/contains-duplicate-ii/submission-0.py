class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        myset = set()
        mapmap = {}
        for i in range(len(nums)):
            if nums[i] not in myset:
                myset.add(nums[i])
                mapmap[nums[i]] = i
            else:
                if abs(i - mapmap[nums[i]]) <= k:
                    return True
                else:
                    mapmap[nums[i]] = i
        return False