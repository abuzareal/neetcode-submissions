class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(set(nums))
        sequence = 1
        longest = 1
        
        if len(nums) == 0:
            return 0;

        for i in range(len(nums)-1):
            if nums[i] == nums[i+1] - 1:
                sequence += 1
            else:
                longest = max(longest, sequence)
                sequence = 1
        return max(longest, sequence)