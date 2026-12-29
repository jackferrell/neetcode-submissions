class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        if not s:
            return True 
        # two pointers

        sI = 0

        for c in t:
    
            if c == s[sI]:
                sI += 1
            
            if sI >= len(s):
                return True

        return False

            



