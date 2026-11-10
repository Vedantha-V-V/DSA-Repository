from math import inf

class Solution:
    def climbStairs(self,n:int,costs:list)->int:
        dp = [inf for _ in range(n+1)]
        dp[0] = 0
        for i,cost in enumerate(costs,1):
            for j in range(i-3,i):
                if j >= 0:
                    dp[i] = min(dp[i],dp[j]+cost+pow(i-j,2))
        return dp[n]


if __name__ == "__main__":
    solution = Solution()
    print(solution.climbStairs(4,[1,2,3,4]))