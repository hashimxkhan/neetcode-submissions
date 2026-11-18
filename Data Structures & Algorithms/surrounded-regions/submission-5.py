class Solution:
    def solve(self, grid: List[List[str]]) -> None:

        rows, cols = len(grid), len(grid[0])


        def dfs(i,j):
            if i < 0 or j < 0 or i >= rows or j >= cols or grid[i][j] != "O":
                return
            grid[i][j] = "H"
            dfs(i+1,j)
            dfs(i,j+1)
            dfs(i-1,j)
            dfs(i,j-1)

        for i in range(rows):
            for j in range(cols):
                if i == rows - 1 or j == cols - 1 or i == 0 or j == 0:
                    dfs(i,j)
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == "O":
                    grid[i][j] = "X"
                if grid[i][j] == "H":
                    grid[i][j] = "O"
        