class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product, zeroes = 1, 0
        res = [0] * len(nums)
        for n in nums:
            if n == 0:
                zeroes += 1
            else:
                product *= n
        
        if zeroes > 1:
            return [0] * len(nums)
        
        for i in range(len(nums)):
        
            if zeroes:
                if nums[i] == 0:
                    res[i] = product
                else:
                    res[i] = 0
            else:
                res[i] = int(product / nums[i])
        return res
