"""Count how many pyramids can be formed out of the fertile land marked 1 including 
inverted pyramids"""
class Solution:
    def countPyramids(self,grid:list[list])->int:
        rows,cols = len(grid),len(grid[0])
        dp = [[0]*cols for _ in range(rows)]
        total = 0
        for row in range(rows-1,-1,-1):
            for col in range(cols):
                if grid[row][col] == 0:
                    dp[row][col] = -1
                elif row == rows-1 or col == 0 or col == cols-1:
                    dp[row][col] = 0
                else:
                    dp[row][col] = min(dp[row+1][col-1],dp[row+1][col],dp[row+1][col+1])+1
                    total += dp[row][col]

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 0:
                    dp[row][col] = -1
                elif row == 0 or col == 0 or col == cols-1:
                    dp[row][col] = 0
                else:
                    dp[row][col] = min(dp[row-1][col-1],dp[row-1][col],dp[row-1][col+1])+1
                    total += dp[row][col]
        return total

if __name__ == "__main__":
    solution = Solution()
    print(solution.countPyramids([[1,1,1],[1,1,1]]))
                
