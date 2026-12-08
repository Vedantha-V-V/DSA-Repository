"""
Minimum Average Absolute Difference between the sum of values present on the left side 
of the index and present on the right side of the index
"""
import sys

class Solution:
    def mimimumAverageDifference(self, nums:list[int])->int:
        prefix = 0
        suffix = sum(nums)
        idx = 0
        n = len(nums)
        res = sys.maxsize
        for i,num in enumerate(nums):
            prefix += num
            suffix -= num
            lavg = prefix//(i+1)
            ravg = suffix//(n-i-1) if n-i-1 > 0 else 0
            diff = abs(lavg-ravg)
            if diff < res:
                res = diff
                idx = i
        return idx

if __name__ == "__main__":
    solution = Solution()
    print(solution.mimimumAverageDifference([2, 5, 3, 9, 5, 3]))