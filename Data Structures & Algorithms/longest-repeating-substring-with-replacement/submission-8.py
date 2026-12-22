class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        start, end = 0, 0
        seen = defaultdict(int)
        longest_string = 0

        while end < len(s):
            seen[s[end]] += 1
                        
            while end-start+1 - max(seen.values()) > k:
                seen[s[start]] -= 1
                start += 1

            longest_string = max(longest_string, end-start+1)
            end+=1

        return longest_string

            


 