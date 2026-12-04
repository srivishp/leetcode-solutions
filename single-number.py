class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        # Following the constraints, this is a bit manipulation problem
        # Performing n XOR(^) 0 = n
        # If there was no constraint for linear runtime complexity and constant space (ie no extra memory)
        # We can use a HashSet.
        # HashMap (dict in python) stores data as key-value pairs for fast lookups
        # While HashSet (set in python) stores only unique elements without associated values.

        # IMPLEMENTING XOR METHOD
        # result = 0
        # for n in nums:
        #     result = n ^ result
        # return result

        # IMPLEMENTING HASH SET METHOD
        numSet = set()
        for n in nums:
            if n not in numSet:
                numSet.add(n)
            else:
                # we can also use numSet.discard(n) instead of numSet.remove(n)
                # numSet.discard(n) is safer as it doesn't throw error if the element doesn't exist in the set
                # But, we are already filtering that condition with "if else" so it is okay
                numSet.remove(n)
        # sets cannot be called like lists(return numArr[i])
        # So we need to pop the element from the set and return it
        return numSet.pop()
