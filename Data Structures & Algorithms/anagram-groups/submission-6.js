class Solution {
    /**
     * @param {string[]} strs
     * @return {string[][]}
     */
    groupAnagrams(strs) {
        const anagrams = {};

        for (const [i, word] of strs.entries()) {
            const count = Array(26).fill(0);

            for (let j = 0; j < word.length; j++) {
                const letter = word[j];
                const index = letter.charCodeAt(0) - "a".charCodeAt(0);

                count[index]++;
            };

            const key = count.join(",");
            if (key in anagrams) {
                anagrams[key].push(word)
            } else {
                anagrams[key] = [word];
            };
        };

        return [...Object.values(anagrams)]
    }
}
