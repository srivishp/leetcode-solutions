class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        # Two pointer method
        """
        Here, p = 0 and q = 1 because no duplicates are allowed, q is the faster pointer.

        If no duplicates are allowed, then p =0 and q = 1
        If two duplicates are allowed, then p =1 and q = 2
        If three duplicates are allowed, then p =2 and q = 3 and so on...
        """
        p = 0
        q = 1

        # Base case, any list with 0 to 1 element is valid
        if len(nums) <= 1:
            return len(nums)

        # WE NEED TO DO IN-PLACE OVERWRITING AS WE ARE NOT ALLOWED TO CREATE A NEW LIST TO HOLD THE RIGHT VALUES
        # To do an in-place replacement we need to advance q forward, and if q encounters a new element, we increment p and assign it to p
        """
        EXAMPLE:
        [1,1,1,1,1,1,1,2,2,3,4,5]
           p           q
        Here, once q reaches 2, we will be replacing the 1 in index = 1 with 2
        We do the same until q reaches 5.

        # THE PROBLEM STATEMENT DOES NOT CARE WHAT ELEMENTS REMAIN AFTER THE FIRST K ELEMENTS.
        """
        while q < len(nums):
            # This line below does what is explained in the example
            # If we find p and q to be same, we increment q until q encounters a new element
            if nums[p] == nums[q]:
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
        # Here, k is just the number of unique elements with no duplicates
        # And p is the last valid index (without extra duplicates) after the loop ends
        # We return p + 1 because p is an index and it starts from 0. But, k is the number of elements.
        return p +1
                      
            
