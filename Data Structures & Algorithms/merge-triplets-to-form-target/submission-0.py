class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        trip = [-1, -1, -1]
        for i in triplets:
            for x in range(3):
                if i[x] > target[x]:
                    break
                if i[x] == target[x]:
                    for y in range(3):
                        trip[y] = max(trip[y], i[y])
        return trip == target