class Solution:
    def search(self, nums: list[int], target: int) -> int:
        l = 0

        r = len(nums) - 1

        m = (l + r) / 2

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
