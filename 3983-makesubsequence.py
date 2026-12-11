class Solution:
    def canMakeSubsequence(self,s:str,t:str)->bool:
        i0 = i1 = j = 0
        while i1 < len(s) and j < len(t):
            if s[i1] == t[j]:
                i1 += 1
            i1 = max(i1,i0+1)
            if s[i0] == t[j]:
                i0 += 1
            j += 1
        return True if i1 == len(s) else False

if __name__ == "__main__":
    solution = Solution()
    print(solution.canMakeSubsequence("cat","chat"))