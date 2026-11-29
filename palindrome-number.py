# Checking for palindrome with pure math and no string conversion
class Solution:
    def isPalindrome(self, x: int) -> bool:
        # We need to assign x to another variable
        # Because, by the time we are done doing x % 10
        # The value of x will be 0, then we cannot compare it to pal
        og_num=x
        pal=0
        if x < 0:
            return False

        if x < 10:
            return True
        
        while x > 0:
           pal = (pal * 10) + (x % 10)
           # Here, we need to assign x = // 10 and not just x // 10
           # Because if we don't update x, we get an infinite loop
           # x = x // 10
           x //= 10
        
        if pal == og_num:
            return True
        else:
            return False



# GOATED SOLUTION with 0ms of run time
# This solution has converted the number to a string, which we didn't do

#class Solution:
#    def isPalindrome(self, x: int) -> bool:
#        q = str(x)
#        return (q == q[::-1])
