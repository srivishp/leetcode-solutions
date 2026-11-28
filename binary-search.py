# In Binary Search, we are splitting the list into halves to find the solution
# For example, if the size of the list is 16, then we are splitting as 16 -> 8 -> 4 -> 2 -> 1
# Since, the search area is reducing by half on each pass, the time complexity is O(Log(n))

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l = 0

        r = len(nums) - 1

        while l <= r:
            # Using // will give an integer but using just / will give a float
            m = (l + r) // 2
            if target > nums[m]:
                l = m + 1
            if target < nums[m]:
                r = m - 1
            if target == nums[m]:
                return m
        return -1
