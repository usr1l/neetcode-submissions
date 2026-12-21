class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        longest_string = 0
        curr_start = 0

        for i, char in enumerate(s):
            if char in seen and seen[char] >= curr_start:
                curr_start = seen[char] + 1

            seen[char] = i
            longest_string = max(longest_string, i - curr_start + 1)
        
        return longest_string