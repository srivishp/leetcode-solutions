# This is an array manipulation problem
# To add the number that is stored as individual digits in an array, we need to reverse the array first
# By reversing the array we make it easy for us to manipulate it, especially for the carry when the digit is 9

class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        i = 0
        result = []
        digits.reverse()

        while i <= len(digits)-1:
            # here we are checking whether the 9 is at the end of the array, so we can simply append one
            # Then reverse the array and return it
            # Example [9,9,9] -> [1, 0, 0, 0]
            if digits[i] == 9 and i == len(digits)-1:
                digits[i] = 0
                digits.append(1)
                digits.reverse()
                return digits
            # This is turn 9 into 0 if it's present in the beginning or somewhere in the middle of the reversed array
            elif digits[i] == 9:
                digits[i] = 0
                i += 1
            # This is for all the non-9 numbers
            # Here, we are incrementing the first digit of the reversed array by 1
            # Basically, the last digit of the original array.
            else:
                digits[i] += 1
                digits.reverse()
                return digits
