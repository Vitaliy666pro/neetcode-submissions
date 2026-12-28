class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)

        results = []
        left = [1] * n
        right = [1] * n

        product = 1

        for i in range(n):
            left[i] = product
            product *= nums[i]

        product = 1

        for i in range(n-1, -1, -1):
            right[i] = product
            product *= nums[i]

        results = []
        for i in range(n):
            results.append(left[i] * right[i])
            
    
        return results

            

        