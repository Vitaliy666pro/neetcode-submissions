class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        ann_dict = {}

        for num in strs:
            curr = "".join(sorted(num))
            if curr in ann_dict:
                ann_dict[curr].append(num)
            else:
                ann_dict[curr] = [num]

        return list(ann_dict.values())

