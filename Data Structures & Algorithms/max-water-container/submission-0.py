class Solution:
    def maxArea(self, nums: List[int]) -> int:
        i, j = 0, len(nums) - 1
        area = 0
        
        while i < j:
            current = min(nums[i], nums[j]) * (j - i)
            area = max(area, current)
            if nums[i] <= nums[j]:
                i += 1
            else:
                j -= 1
        
        return area