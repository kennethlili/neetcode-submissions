"""
'1' -> land
'0' -> water
count and return the number of numIslands
islands are connected horizontally or vertically

outofbound or '0' or visited

loop thru every grid value
expand if '1'
mark them as visited -> global

time: O(r * c)
space : O(r * c)
"""


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROW, COL = len(grid), len(grid[0])
        DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        res = 0
        # visited = set()

        def dfs(r, c):
            if r < 0 or r >= ROW or c < 0 or c >= COL or grid[r][c] == "0" or grid[r][c] == "#":
                return 0
            # visited.add((r, c))
            grid[r][c] = "#"
            for tr, tc in DIRS:
                dfs(r + tr, c + tc)
            return 1

        for r in range(ROW):
            for c in range(COL):
                res += dfs(r, c)
        return res
