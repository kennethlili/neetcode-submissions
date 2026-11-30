"""
grid
    0 -> cannot access
    1 -> island, can access further
    r and c len are not same
horizontally or vertically
OOB means no access
find the max area of the islands, otherwise return 0

loop thru all the cell
marked them as visited on our way (global)
"""


class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        area = 0
        visited = set()
        DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        ROW, COL = len(grid), len(grid[0])

        def dfs(r, c):

            if r < 0 or r >= ROW or c < 0 or c >= COL or grid[r][c] == 0 or (r, c) in visited:
                return 0
            visited.add((r, c))
            area = 1
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                area += dfs(nr, nc)
            return area

        for r in range(ROW):
            for c in range(COL):
                area = max(area, dfs(r, c))
        return area
