class Solution:
    def maxSelectedElements(self, nums)->int:
        nums.sort()
        res = 0
        dp = {}
        for num in nums:
            dp[num+1] = dp.get(num,0) + 1
            dp[num] = dp.get(num-1,0) + 1
            res = max(res,dp[num],dp[num+1])
        return res

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxSelectedElements([2, 1, 5, 1, 1]))