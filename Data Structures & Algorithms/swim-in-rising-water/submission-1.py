import heapq

class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        n = len(grid)

        
        heap = [(grid[0][0], 0, 0)]
        time = 0
        visited = set((0, 0))

        while heap:
            elevation, i, j = heapq.heappop(heap)
            time = max(time, elevation)
            if (i, j) == (n-1, n-1):
                return time

            for di, dj in directions:
                ni, nj = i+di, j+dj
                if 0 <= ni < n and 0 <= nj < n and (ni, nj) not in visited:
                    heapq.heappush(heap, (grid[ni][nj], ni, nj))
                    visited.add((ni, nj))
    
        return -1
            
            







            