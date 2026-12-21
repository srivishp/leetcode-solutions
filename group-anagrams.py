class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        """
        For this problem, we are trying to group anagrams by their alphabetical order.
        We shall be using a dict to create such groups
        Example: strs = ["eat","tea","tan","ate","nat","bat","ant"]
        {
        "aet": ["tea", "ate", "eat"],
        "abt": ["bat"]
        "ant": ["ant", "tan", "nat"]
        }
        """
        # defaultdict is a class name from the collections import
        # Here, if there is no value present in the dict, the default value will be set to []
        # Hence, defaultdict(list) 
        result = defaultdict(list)
        for s in strs:
            # Setting a key for the result dict
            # Here the key will be a sorted version of each s in strs
            # This is because the sorted version of anagrams will be the same
            key = "".join(sorted(s))
            # Appending the string to the values list for that specific key as shown in the example
            # append is an in-place operation which modifies the existing list, so it returns None
            result[key].append(s)
            
        # Returning a list of lists, where each list contains string values
        return list(result.values())
