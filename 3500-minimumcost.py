"""
Calculate minimum cost making any number of divides such that for nums[l...r] cost is 
(nums[0] + nums[1] + ... + nums[r] + k * i) * (cost[l] + cost[l + 1] + ... + cost[r])
"""
import math

class Solution:
    def minimumCost(self,nums:list[int],cost:list[int],k)->int:
        n = len(nums)
        prefixNum = [0 for _ in range(n+1)]
        prefixCost = [0 for _ in range(n+1)]
        numSum = 0
        dp = [math.inf]*n + [0]
        for i in range(1,n+1):
            numSum += nums[i-1]
            prefixNum[i] = numSum

        costSum = 0
        for i in range(1,n+1):
            costSum += cost[i-1]
            prefixCost[i] = costSum

        for i in range(n-1,-1,-1):
            for j in range(n):
                dp[i] = min(dp[i],prefixNum[j+1]*(prefixCost[j+1]-prefixCost[i])+k*(prefixCost[n]-prefixCost[i])+dp[j+1])

        return dp[0]


if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumCost([3,1,4],[4,6,6],1))