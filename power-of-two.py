class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        # We are doing Bitwise AND(&) operation
        # Binary is in powers of two, so 8 = 1000 and 7 = 0111
        # We do AND for each bit of 8 and 7 (bitwise AND) we should get zero
        return n > 0 and n & (n-1) == 0

        # Let us implement without using Binary operations
        # Since the max power of two is 31 as per the constraints
        for i in range(31):
            res = 2**1
            if res == n:
                return True
        return False
