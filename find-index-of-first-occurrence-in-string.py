class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        """
        To find the first occurrence of a substring,
        the length of our filter and the max limit/range of the index of our loop should not exceed the length of the needle
        """
        limit = len(haystack)-len(needle)
        # We need only the starting position of the needle in the haystack, so i will suffice
        # Unlike checking if a substring exists in a text where you need to match the entire substring
        for i in range(limit + 1): # Here we need to do limit + 1 because range(stop-value) is exclusive
            # Limitng the size of the substring using slicing
            # i+len(needle) because stop in [start:stop:step] is exclusive, but start is inclusive
            # So, even doing len(needle)-1 is incorrect, as it will be excluded
            if haystack[i:i+len(needle)] == needle:
                # Returning the starting index
                return i
        return -1
