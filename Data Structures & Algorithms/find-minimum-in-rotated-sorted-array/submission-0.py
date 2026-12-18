class Solution:
    def findMin(self, nums: List[int]) -> int:
        i, j = 0, len(nums) - 1
        res = float("inf")

        while i <= j:
            if nums[i] < nums[j]:
                res = min(res, nums[i])
                break

            mid = i + (j - i) // 2
            res = min(res, nums[mid])

            if nums[mid] >= nums[i]:
                i = mid + 1
            
            else:
                j = mid - 1

        return res