class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        freq = [0] * 26

        for i in range(len(s1)):
            freq[ord(s1[i]) - ord('a')] += 1

        for j in range(len(s1)):
            freq[ord(s2[j]) - ord('a')] -= 1
        
        start = 0
        end = len(s1)-1

        while end < len(s2):
            if not any(freq):
                return True
            end += 1

            if end == len(s2):
                break

            freq[ord(s2[end]) - ord('a')] -= 1

            freq[ord(s2[start]) - ord('a')] += 1
            start += 1

        return False
            




