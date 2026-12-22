class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        start, end = 0, 0
        seen = defaultdict(int)
        longest_string = 0
        max_freq = 0

        while end < len(s):
            seen[s[end]] += 1
            max_freq = max(max_freq, seen[s[end]])
                        
            while end-start+1 - max_freq > k:
                seen[s[start]] -= 1
                start += 1

            longest_string = max(longest_string, end-start+1)
            end+=1

        return longest_string

            


 