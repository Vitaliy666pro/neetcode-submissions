class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        s_dict = {}
        t_dict = {}

        for symbol in sorted(s):
            s_dict[symbol] = s_dict.get(symbol, 0) + 1

        for symbol in sorted(t):
            t_dict[symbol] = t_dict.get(symbol, 0) + 1

        return s_dict == t_dict
    
        