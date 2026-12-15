class Solution:
    def maxArea(self, heights: List[int]) -> int:
        def water_amount(height, left, right):
            return height * (right - left)
        
        max_water = 0
        p1, p2 = 0, len(heights)-1
        
        while p1<p2:
            l, r = heights[p1], heights[p2]
            curr_water_amount = water_amount(min(l, r), p1, p2)

            max_water = max(curr_water_amount, max_water)
            
            if l < r:
                p1 += 1
            else:
                p2 -= 1
                
        
        return max_water

            