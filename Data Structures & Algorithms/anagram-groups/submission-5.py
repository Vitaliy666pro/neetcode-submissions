class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        seen = {}

        for word in strs:
            curr = "".join(sorted(word))
            if curr in seen:
                seen[curr].append(word)
            else:
                seen[curr] = [word]       

        return list(seen.values())