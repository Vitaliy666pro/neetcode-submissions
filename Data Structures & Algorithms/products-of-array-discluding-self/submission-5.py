class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        left = [1] * n
        right = [1] * n
        result = []

        product = 1
        for i in range(n):
            left[i] = product
            product *= nums[i]

        product = 1
        for i in range(n-1, -1, -1):
            right[i] = product
            product *= nums[i]
            
        for i in range(n):
            result.append(left[i] * right[i])

        return result