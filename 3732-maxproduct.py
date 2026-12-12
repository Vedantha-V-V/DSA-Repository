class Solution:
    def maxProduct(self,nums:list[int])->int:
        nums.sort(key=lambda x:abs(x))
        res = nums[-1]*nums[-2]
        return res*10**5 if res>0 else -res*10**5

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxProduct([-5,7,0]))