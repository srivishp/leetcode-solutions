class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # set instead of a list will optimize the solution from O(n^2) to O(n) time complexity
        # this is because set() uses a hashmap under the hood and stores/searches/tracks data using memory addresses. Therefore it is O(1), as an array item is tracked by a single address
        # list however is a O(n) store/search inside a for loop which is also O(n)
        # there is no optimization under the hood and it just sequentially runs the program that may cause exceeded time limit
        numCount = set()
        for n in nums:
            if n not in numCount:
                numCount.add(n)
            else:
                return True
        return False
  """
  
How a Hash Set Works Under the Hood
numCount = set()
When you run numCount.add(n) or if n in numCount, Python performs three fast steps:
1. Hashing (hash(n)): Python passes your number through a built-in hash function to turn it into a large integer (a "hash value"). For integers, the hash is usually the number itself or a simple math transformation.
2. Indexing (Modulo math): Python takes that hash value and maps it to a specific slot (or "bucket") in an internal array using simple math (like hash_value % array_size).
3. Direct Jump: Python goes straight to that exact memory address. If the slot is empty, n is not in the set. If n is already sitting in that slot, you have a duplicate.


Problem with list:
  Doing an O(n) lookup inside an O(n) loop results in O(n^2) time complexity, which will time out on large test cases in LeetCode 217
  """
