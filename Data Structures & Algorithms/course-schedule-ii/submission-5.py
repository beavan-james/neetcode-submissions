class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        mapmap = defaultdict(list)

        for i, x in prerequisites:
            mapmap[i].append(x) #create lists of prereqs
        
        cycle, visit = set(), set()

        def dfs(i):
            if i in cycle:
                return False
            if i in visit:
                return True
            
            cycle.add(i)
            for pre in mapmap[i]:
                if dfs(pre) == False:
                    return False
            cycle.remove(i)
            visit.add(i)
            res.append(i)
        
        for i in range(numCourses):
            if dfs(i) == False:
                return []
        return res