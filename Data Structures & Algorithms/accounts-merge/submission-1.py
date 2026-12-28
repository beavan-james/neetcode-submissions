from collections import defaultdict
from typing import List

class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        adjList = defaultdict(list)
        mapmap = {} # email -> account name
        
        # 1. Build the graph
        for account in accounts:
            name = account[0]
            first_email = account[1]
            mapmap[first_email] = name
            
            for email in account[2:]:
                mapmap[email] = name
                # Connect first_email to every other email in this account
                adjList[first_email].append(email)
                adjList[email].append(first_email)

        seen = set()
        res = []

        # Helper DFS to find all connected emails
        def dfs(email, mylist):
            seen.add(email)
            mylist.append(email)
            for neighbor in adjList[email]:
                if neighbor not in seen:
                    dfs(neighbor, mylist)

        # 2. Traverse every unique email
        for email in mapmap:
            if email not in seen:
                mylist = []
                dfs(email, mylist)
                mylist.sort()
                mylist.insert(0, mapmap[email])
                res.append(mylist)

        return res
