class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:

        i = 0
        while i <= len(nums) - 1:
            if nums[i] == val:
                nums.pop(i)
            else:
                i += 1
        k = len(nums)

        return k
