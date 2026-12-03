class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        maxArea = 0

        while left < right:
            # area = length * breadth
            # here, breadth is the height of container wall that is minimum (minimum because if not, the water will overflow)
            currentArea = (right-left) * min(height[left], height[right])
            maxArea = max(currentArea, maxArea)

            # incrementing/decrementing the walls to check if a higher volume can be obtained
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        
        return maxArea
        
