class Solution:
    def reverse(self, x: int) -> int:
        MAX_INT = 2**31 - 1
        revNum = 0
        actualNum = x
        x = abs(x)


        if actualNum == 0:
            return 0
        

        while x > 0:

            digit = x % 10

            # Check BEFORE multiplying revNum by 10
            # Checking for 8 as first digit, as it may exceed the MIN Limit (-2147483648)
            if revNum > MAX_INT // 10 or (revNum == MAX_INT // 10 and digit > (8 if actualNum < 0 else 7)):
                return 0

            revNum = (revNum * 10) + digit
            x = x // 10

        if actualNum < 0:
            revNum = -revNum
        
        if revNum > (2**31 - 1) or revNum < -2**31:
            return 0
          
        # For this problem, ALWAYS return revNum at the END OF YOUR CODE
        # Because the number can become exceed either positive or negative limit upon reversing
        return revNum
