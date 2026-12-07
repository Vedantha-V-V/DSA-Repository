class Solution:
    def minimumBuckets(self,hamsters:str)->int:
        res = 0
        n = len(hamsters)
        i = 0
        while i < n:
            if hamsters[i] == 'H':
                if i+1<n and hamsters[i+1] == '.':
                    res+=1
                    i+=2
                elif i and hamsters[i-1] == '.':
                    res+=1
                else:
                    return -1
            i+=1
        return res

if __name__ == "__main__":
    solution = Solution()
    print(solution.minimumBuckets("H..H"))