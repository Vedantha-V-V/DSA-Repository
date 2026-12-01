# Find the Nth number divisible by a,b or c a.k.a Ugly Number
from math import lcm

class Solution:
    def nthUglyNumber(self,n:int,a:int,b:int,c:int)->int:
        lcm_ab = lcm(a,b)
        lcm_bc = lcm(b,c)
        lcm_ac = lcm(a,c)
        lcm_abc = lcm(a,b,c)
        def feasible(x:int)->int:
            count = (x//a + x//b + x//c - x//lcm_ab - x//lcm_bc - x//lcm_ac + x//lcm_abc)
            return count >= n
        left,right = 1,2*10**9
        res = -1
        while left <= right:
            mid = (left+right)//2
            if feasible(mid):
                right = mid - 1
                res = mid
            else:
                left = mid + 1 
        return res



if __name__ == "__main__":
    solution = Solution()
    print(solution.nthUglyNumber(n=3,a=2,b=3,c=5))