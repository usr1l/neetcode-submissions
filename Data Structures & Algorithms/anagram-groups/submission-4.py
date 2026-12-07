class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = {}
        
        for i, word in enumerate(strs):
            count = [0] * 26

            for j, letter in enumerate(word):
                index = ord(word[j]) - ord("a")
                
                count[index] += 1

            tuple_count = tuple(count)

            if tuple_count in anagrams:
                anagrams[tuple_count].append(word)

            else:
                anagrams[tuple_count] = [word]

        return [*anagrams.values(
            
        )]
            