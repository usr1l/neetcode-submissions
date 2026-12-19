class Solution:
    def trap(self, height: List[int]) -> int:
        l, r = 0, len(height) - 1
        left_max, right_max = height[0], height[len(height) - 1]
        total_water = 0

        while l < r:
            if left_max < right_max:
                l += 1
                curr_wall_height = height[l]
                curr_water_level = min(left_max, right_max) - curr_wall_height
                if curr_water_level > 0:
                    total_water += curr_water_level

                left_max = max(curr_wall_height, left_max)

            else:
                r -= 1
                curr_wall_height = height[r]
                curr_water_level = min(right_max, left_max) - curr_wall_height

                if curr_water_level > 0:
                    total_water += curr_water_level

                right_max = max(curr_wall_height, right_max)
            

        
        return total_water