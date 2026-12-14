class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        
        nums.sort()

        if len(nums) < 3:
            return []

        p1 = 0

        while p1 < len(nums)-2:
            target = 0 - nums[p1]
            p2, p3 = p1+1, len(nums)-1
            while p2<p3:
                if nums[p2] + nums[p3] < target:
                    p2+=1
                elif nums[p2] + nums[p3] > target:
                    p3-=1

                else:
                    res.add((nums[p1], nums[p2], nums[p3]))
                    p2+=1

        
            p1+=1

        return [list(tup) for tup in res]