class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # Two pointer method
        """
        Here, p = 1 and q = 2 because 2 duplicates are allowed, the 0th element can be the same as the 1st, so we can ignore it.|

        If no duplicates are allowed, then p =0 and q = 1
        Since, two duplicates are allowed, p =1 and q = 2
        If three duplicates are allowed, then p =2 and q = 3 and so on...
        """
        p = 1
        q = 2

        # Base case, since 2 duplicates are allowed.
        # Any list with 0 to 2 elements is valid
        if len(nums) <= 2:
            return len(nums)

        # WE NEED TO DO IN-PLACE OVERWRITING AS WE ARE NOT ALLOWED TO CREATE A NEW LIST TO HOLD THE RIGHT VALUES
        # To do an in-place replacement we need to advance q forward, and if q encounters a new element, we increment p and assign it to p
        """
        EXAMPLE:
        [1,1,1,1,1,1,1,1,2,2,3,4,5]
           p             q
        Here, once q reaches 2, we will be replacing the 1 in index = 1 with 2
        We do the same until q reaches 5.

        # THE PROBLEM STATEMENT DOES NOT CARE WHAT ELEMENTS REMAIN AFTER THE FIRST K ELEMENTS.
        """
        while q < len(nums):
            # This line below does what is explained in the example
            # If we find p-1, p, q to be same, we increment q until q encounters a new element
            if nums[p-1] == nums[q] and nums[p] == nums[q]:
                q += 1
            # Once q encounters the new element, we enter the ELSE block
            else:
                # Incrementing p by 1
                p +=1
                # Assigning the new unique element to p
                nums[p] = nums[q]
                # Incrementing q, sending it further to hunt for elements
                # HERE, P & Q ARE INDEXES, so it doesn't matter if q encounters the same numbers as seen before in the list, as the indexes are unique and will never be equal.
                q += 1
        # The problem statement asks us to return k
        # Here, k is just the number of unique elements with at most 2 duplicates
        # And p is the last valid index (without extra duplicates) after the loop ends
        # We return p + 1 because p is an index and it starts from 0. But, k is the number of elements.
        return p +1
                      
            
