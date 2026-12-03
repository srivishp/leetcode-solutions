class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        wordList = []
        # strip(), without any args, by default removes all trailing and leading spaces,tabs etc..
        wordList = s.strip().split(" ")
        return len(wordList[-1])
        
