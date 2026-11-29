class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # Before we do anything, if the lengths don't match they can never be anagrams
        if len(s) != len(t):
            return False


        # Convert the string to a list first
        string = list(s)
        target = list(t)

        # sort() sorts the string in place and returns None
        # So, if we assign it to a variable it will be None
        string.sort()
        target.sort()


        return string == target
        
        # Or we can do return sorted(s) == sorted(t)
        # Because, sorted actually returns a new list

        #.sort() modifies a list in-place and returns None, while sorted() accepts any iterable(strings, tuples, lists) and returns a brand-new sorted list without changing the original.

        # But sort() is more memory efficient than sorted()

        # We can do a return Counter(s) == Counter(t)
        # Counter is a built in function that creates hashmaps
        # It accounts for all the mistakes one can make (like fetching for keys that don't exist)
        # and reduces the lines of code and hassle.

        # BUT THESE SHORTCUTS MAY NOT BE THE BEST WAY FOR AN INTERVIEW!
