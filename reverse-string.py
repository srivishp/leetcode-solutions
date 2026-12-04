class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        # PYTHON TRICK
        """
        # s.reverse() modifies the list in-place(original string)
        # It is O(1) space and doesn't return anything
        # Only applicable for lists(arrays)
        # s.reverse()

        # s[::-1] returns a reversed sequence and keeps the original unchanged
        # It is O(n) space as it created a new variable
        # Applicable for all sequences (lists, strings, tuples..)
        """
        # BUT WE CANNOT DO THIS IN AN INTERVIEW. WE NEED TO MANUALLY REVERSE THE LIST
        # Using two-pointer method
        l = 0
        r = len(s)-1
        temp = ""

        while l < r:
            temp = s[r]
            s[r] = s[l]
            s[l] = temp
            l += 1
            r -= 1
