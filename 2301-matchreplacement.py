"""
Checking if a pattern can be made a substring of a text based on replacements done as per mapping
to the pattern 
"""
from collections import defaultdict

class Solution:
    def matchReplacement(self,s:str,sub:str,mappings:list[list[str]])->int:
        replacement = defaultdict(set)
        for old_char,new_char in mappings:
            replacement[old_char].add(new_char)

        for i in range(len(s)-len(sub)+1):
            substr = s[i:i+len(sub)]
            match = True
            for substr_char,sub_char in zip(substr,sub):
                if not (substr_char == sub_char or substr_char not in replacement[sub_char]):
                    match = False
                    break

            if match:
                return True

        return False

if __name__ == "__main__":
    solution = Solution()
    print(solution.matchReplacement("fool3e7bar","leet",[["e","7"],["t","7"],["t","8"]]))