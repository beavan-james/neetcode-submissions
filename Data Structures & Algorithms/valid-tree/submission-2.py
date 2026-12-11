class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n != len(edges) + 1:
            return False

        adjList = defaultdict(list)
        for i in edges:
            adjList[i[0]].append(i[1])
            adjList[i[1]].append(i[0])

        visited = set()
        print(adjList)

        def cycleCheck(curr, prev):
            visited.add(curr)
            for i in adjList[curr]:
                print(i, curr, prev)
                if i in visited and i != prev:
                    print("activate")
                    return False
                if i != prev:
                    if cycleCheck(i, curr) == False:
                        print("active")
                        return False

        if cycleCheck(0, -1) == False:
            return False
        if len(visited) != n:
            return False
        return True