class Solution:
    def addDigits(self, num: int) -> int:
        if 0 <= num <= 9:
            return num
        # This while loop is required to ensure that after doing num // 10 on the last digit of a number
        # The inner loop ends, so we need an external loop wrapping num > 0 to add the digits further
        # The num only needs processing if it is greater than 9
        while num > 9:
            final = 0
            while num > 0:
                final += num % 10
                num //= 10
            # Here, we need to assign final to num because we are checking if num > 0 & processing it
            # If, we don't assign to num and process final > 0 instead of num > 0, we would be adding the digits of final to the final. Consider 38. On the first round we get final = 11
            # Example: final = 11;  11 + 1, instead of 1 + 1
            # Hence we need to re-introduce num here, outside the inner while loop
            num = final
        return final

        # ANOTHER GOATED SOLUTION USING BASE 9
        # This works because all the numbers are base 10
        # If we remove 1 and take a remainder then add 1 we get total of digits
        # Do homework on logs and bases
        # if num == 0:
        #     return num
        # return 1 + (num -1) % 9
