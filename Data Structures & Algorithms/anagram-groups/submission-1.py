class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        from collections import defaultdict
        BASE = ord('a')

        anas = defaultdict(list)

        for string in strs:
            
            encoding = [0] * 26
            for c in string:
                encoding[ord(c) - BASE] += 1

            anas[tuple(encoding)].append(string)


        return [v for v in anas.values()]