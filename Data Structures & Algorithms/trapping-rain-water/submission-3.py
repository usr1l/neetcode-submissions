class Solution:
    def trap(self, height: List[int]) -> int:
        trapped_water = 0
        left, right = 0, len(height) - 1
        left_max, right_max = height[left], height[right]

        while left < right:
            if left_max < right_max:
                left += 1
                curr_height = height[left]
                left_max = max(left_max, curr_height)
                if curr_height < left_max:
                    trapped_water += left_max - curr_height
                
            else:
                right -= 1
                curr_height = height[right]
                right_max = max(right_max, height[right])
                if curr_height < right_max:
                    trapped_water += right_max - curr_height


        return trapped_water

