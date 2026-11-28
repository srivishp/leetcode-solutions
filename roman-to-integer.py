class Solution:
    def romanToInt(self, s: str) -> int:
        roman = {
            "I" : 1,
            "V" : 5,
            "X" : 10,
            "L" : 50,
            "C" : 100,
            "D" : 500,
            "M" : 1000
        }
        # Example LVIII (58)
        result =0
        # length of string here is 5 
        for i in range(len(s)):
            # when i reaches the penultimate I with index 3
            # We are checking whether it is less than the len(s)
            # That is [if i+1 < len(s)]
            # If we use len(s)-1 on line 15 then we will count it wrong
            if i+1 < len(s) and roman[s[i]] < roman[s[i+1]]:
                result -=  roman[s[i]]
            else:
                result += roman[s[i]]
        return result
