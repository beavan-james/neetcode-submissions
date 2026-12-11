class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n != len(edges) + 1:
            return False

        adjList = defaultdict(list)
        for i in edges:
            adjList[i[0]].append(i[1])
            adjList[i[1]].append(i[0])

        visited = set()

        def cycleCheck(curr, prev):
            visited.add(curr)
            for i in adjList[curr]:
                if i in visited and i != prev:
                    return False
                if i != prev:
                    if not cycleCheck(i, curr):
                        return False
            return True

        if cycleCheck(0, -1) == False:
            return False
        if len(visited) != n:
            return False
        return True