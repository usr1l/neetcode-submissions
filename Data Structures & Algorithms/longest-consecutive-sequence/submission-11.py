class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        longest_count = 0

        for num in num_set:
            curr_count = 1
            if num - 1 not in num_set:
                while num + 1 in num_set:
                    num += 1
                    curr_count += 1

                longest_count = max(longest_count, curr_count)

            else:
                continue
                
        return longest_count
                           