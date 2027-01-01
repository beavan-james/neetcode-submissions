class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        heap = []
        res = []
        for i in arr:
            heap.append((abs(i-x), i))
        heapq.heapify(heap)
        for i in range(k):
            x, y = heapq.heappop(heap)
            res.append(y)
        res.sort()
        return res