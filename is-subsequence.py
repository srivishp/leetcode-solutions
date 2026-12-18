"""
A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of the characters 
without disturbing the relative positions of the remaining characters.
(i.e., "ace" is a subsequence of "abcde" while "aec" is not).
"""

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # Two pointer method, one for subsequence and the other for text
        p = 0
        q = 0
        
        # Ensuring the pointers stay within their respective ranges of subsequence and text
        # Using a single while loop to avoid infinite loop/time exceeded errors
        while p < len(s) and q < len(t):
            # Comparing element in the subsequence to element in the text
            if s[p] == t[q]:
                # If we get what we want, we move forwards in both s & t
                p += 1
                q += 1
            else:
                # If the elements don't match, we only increment q to compare with other letters in text
                q += 1
        # Here, we need to return if p  has reached the length of the subsequence to ensure that all the characters in it have been compared to the text. A hard-coded return True or False won't cut it.
        return p == len(s)
                    
