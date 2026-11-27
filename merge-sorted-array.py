class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # Noting the lengths of arrays according to the question (although unnecessary)
        m = len(nums1) - len(nums2)
        n = len(nums2)

        # Sorting based on comaprison
        temp_arr = []
        for i in range(m):
            temp_arr.append(nums1[i])

        # Pointers of temp_arr, nums2 & nums1 respectively
        i = 0
        j = 0
        k = 0


        
        while i < m and j < n:
            if temp_arr[i] <= nums2[j]:
                nums1[k] = temp_arr[i]
                i += 1
            else:
                nums1[k] = nums2[j]
                j += 1
            k += 1
                
        # Adding remaining elements from temp_arr
        while i < m:
            nums1[k] = temp_arr[i]
            i += 1
            k += 1
        while j < n:
            nums1[k] = nums2[j]
            j += 1
            k += 1
       
        
