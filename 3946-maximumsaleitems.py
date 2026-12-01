from math import inf

class Solution:
    def maximumSaleItems(self,items:list,budget:int) -> int:
        dp = [0 for _ in range(budget+1)]
        min_price = inf
        for factor,price in items:
            min_price = min(price,min_price)
            free = sum(factor_j%factor==0 for factor_j,_ in items)
            for j in range(budget,price-1,-1):
                dp[j] = max(dp[j],dp[j-price]+free)
        return max(val+(budget-i)//min_price for i,val in enumerate(dp))

if __name__ == "__main__":
    solution = Solution()
    print(solution.maximumSaleItems([[6,2],[2,6],[3,4]],9))
