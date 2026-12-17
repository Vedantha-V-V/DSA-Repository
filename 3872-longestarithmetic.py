"""
Longest sequence that can be formed that is in Arithmetic Progression
"""
class Solution:
    def longestArithmetic(self,nums:list)->int:
        n = len(nums)
        left = [2 for _ in range(n)]
        right = [2 for _ in range(n)]
        left[0] = right[n-1] = 1
        for i in range(2,n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        for i in range(n-3,-1,-1):
            if nums[i] - nums[i+1] == nums[i+1] - nums[i+2]:
                right[i] = right[i+1] + 1

        res = max(left)
        for i in range(n):
            if i > 0:
                res = max(res,left[i-1]+1)
            if i < n-1:
                res = max(res,right[i+1]+1)
            if 0 < i < n-1:
                gap = nums[i-1] - nums[i+1]
                if gap%2:
                    continue
                d = gap//2
                l = left[i-1] if i>1 and nums[i-2] - nums[i-1] == d else 1
                r = right[i+1] if i<n-2 and nums[i+1] - nums[i+2] == d else 1
                res = max(res,l+r+1)
        
        return res

if __name__ == "__main__":
    solution = Solution()
    print(solution.longestArithmetic([9,7,5,10,1]))