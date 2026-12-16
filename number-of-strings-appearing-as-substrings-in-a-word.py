class Solution:
    def numOfStrings(self, patterns: list[str], word: str) -> int:
        """
        Find the number of patterns that appear in a word
        Example: patterns = ["a","abc","bc","d"], word = "abc"
        Output: 3
        """
        count = 0
        for p in patterns:
            if p in word:
                count += 1
        return count
