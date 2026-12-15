"""Farmland is marked as 1 and we must find groups of such farmland surrounded by forest marked
as 0 in the grid
"""
class Solution:
    def findFarmland(self,land:list[list])->list[list]:
        rows,cols = len(land), len(land[0])
        result = []
        for row in range(rows):
            for col in range(cols):
                if land[row][col] == 0:
                    continue
                if (row>0 and land[row-1][col] == 1) or (col>0 and land[row][col-1] == 1):
                    continue
                bottom_row,right_col = row,col
                while bottom_row+1 < rows and land[bottom_row+1][col] == 1:
                    bottom_row+=1
                while right_col+1 < cols and land[row][right_col+1] == 1:
                    right_col+=1
                result.append([row,col,bottom_row,right_col])
        return result

if __name__ == "__main__":
    solution = Solution()
    print(solution.findFarmland([[1,0,0],[0,1,1],[0,1,1]]))