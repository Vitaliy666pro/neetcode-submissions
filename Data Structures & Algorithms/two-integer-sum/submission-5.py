class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        """o(n) time and o(n) space"""
        
        seen = {}

        for i, el in enumerate(nums):
            need = target - el
            if need not in seen.keys():
                seen[el] = i
            else:
                return [seen[need], i]
        return [] 