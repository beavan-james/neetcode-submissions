class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        noprereq = numCourses
        mapmap = defaultdict(list)
        for i in prerequisites:
            mapmap[i[0]].append(i[1])

        visit, cycle = set(), set()
        print(mapmap)
        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visit:
                return True
            
            cycle.add(crs)
            for pre in mapmap[crs]:
                if dfs(pre) == False:
                    return False
            cycle.remove(crs)
            visit.add(crs)
            res.append(crs)
            return True
        
        for i in range(numCourses):
            if dfs(i) == False:
                return []
        return res
