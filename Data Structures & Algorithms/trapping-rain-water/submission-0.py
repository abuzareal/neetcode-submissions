class Solution:
    def trap(self, height: List[int]) -> int:
        res, i, j = 0, 0, len(height) - 1
        leftMax, rightMax = height[i], height[j]
        
        while i < j:
            if leftMax < rightMax:
                i += 1
                leftMax = max(height[i], leftMax)
                res += leftMax - height[i]
            else:
                j -= 1
                rightMax = max(height[j], rightMax)
                res += rightMax - height[j]

        return res
