from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        frequency = 26 * [0]

        for i in range(len(s)):
            s_index = ord(s[i]) - ord("a")
            t_index = ord(t[i]) - ord("a") 
            frequency[s_index] += 1
            frequency[t_index] -= 1

        return all(count == 0 for count in frequency)
