class Solution:
    def minLights(self,lights:list[int])->int:
        n = len(lights)
        diff = [0 for _ in range(n+1)]
        for i in range(n):
            if lights[i] > 0:
                diff[max(0,i-lights[i])] += 1
                diff[min(n,i+lights[i]+1)] -= 1

        res = cover = dark = 0
        for i in range(n):
            cover += diff[i]
            if cover > 0:
                res += (dark+2)//3
                dark = 0
            else:
                dark += 1
        return res + (dark+2)//3

if __name__ == "__main__":
    solution = Solution()
    print(solution.minLights([0,0,0,2,0]))