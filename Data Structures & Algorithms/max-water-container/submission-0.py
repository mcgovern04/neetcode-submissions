class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left = 0
        right = len(heights) - 1
        max_area = 0
        
        while left != right:
            min_height = min(heights[left], heights[right])
            area = (right - left) * min_height
            
            if area > max_area:
                max_area = area
            
            if min_height == heights[left]:
                left += 1
            elif min_height == heights[right]:
                right -= 1

        return max_area 

