class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # use priority queue, priority: cost, task: stops, to
        heap = []
        minCost = math.inf

        adjList = defaultdict(list)
        for i in flights:
            adjList[i[0]].append((i[1], i[2])) # list holds tuples of (to, cost)
        
        for i in adjList[src]: # tuples (to, cost) need to add stops
            heapq.heappush(heap, (i[1], 0, i[0])) # cost, stops, to
        
        minStops = {src: -1}
        while heap:
            cost, stops, to = heapq.heappop(heap)
            if stops > k:
                continue
            if to == dst:
                return cost
            if to not in minStops or stops < minStops[to]:
                minStops[to] = stops
                for nxt, w in adjList[to]:
                    heapq.heappush(heap, (cost + w, stops + 1, nxt))
        return -1


