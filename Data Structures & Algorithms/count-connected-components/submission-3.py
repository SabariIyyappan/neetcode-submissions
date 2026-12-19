from collections import defaultdict
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # build out the graphs
        # iterate through 1 -> n: and add 1 every time if number i is not visited already
        # mark every nodes in the graph during any dfs() invoke

        adjList = defaultdict(list)

        for u, v in edges:
            adjList[u].append(v)
            adjList[v].append(u)
        
        visited = set()
        count = 0
        def dfs(i):
            if i in visited:
                return
            
            visited.add(i)

            for j in adjList[i]:
                dfs(j)
            
            return


        for i in range(n):
            if i not in visited:
                dfs(i)
                count += 1
        
        return count
        
