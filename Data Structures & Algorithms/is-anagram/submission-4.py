class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        "time is O(n) two liner passes O(2n) and we ignore constant so O(n)"
        "space is O(k) in that case we limited by lowercase english alphabet so space is O(26) -> O(1)" 

        if len(s) != len(t):
            return False
 
        s_dict, t_dict = {}, {}

        for letter in s:
            s_dict[letter] = s_dict.get(letter, 0) + 1

        for letter in t:
            t_dict[letter] = t_dict.get(letter, 0) + 1

        return s_dict == t_dict

        