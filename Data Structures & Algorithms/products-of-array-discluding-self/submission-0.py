class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product, res, zero_count = 1, [], 0;
        for n in nums:
            if n != 0:
                product = n * product
            else:
                zero_count += 1
        
        if zero_count > 1:
            return [0] * len(nums)
        
        for i, n in enumerate(nums):
            if zero_count:
                if n != 0:
                    curr = 0
                else:
                    curr = product
                res.append(int(curr))
            else:
                res.append(int(product // n))
        
        return res