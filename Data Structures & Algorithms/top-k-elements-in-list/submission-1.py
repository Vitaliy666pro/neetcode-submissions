class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}

        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1
        
        pairs = sorted(frequency.items(), key=lambda item: item[1], reverse=True)

        return [num for num, count in pairs[:k]]
        