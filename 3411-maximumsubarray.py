from math import lcm,gcd
class Solution:
    def maxLength(self,nums:list)->int:
        n = len(nums)
        res = 0
        for i in range(n):
            prod = 1
            current_gcd = 0
            current_lcm = 1
            for j in range(i,n):
                prod = prod*nums[j]
                current_gcd = gcd(current_gcd,nums[j])
                current_lcm = lcm(current_lcm,nums[j])
                if prod == current_gcd*current_lcm:
                    res = max(res,j-i+1)
        return res

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxLength([1,2,1,2,1,1,1]))