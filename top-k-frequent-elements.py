class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
    # TIME: O(NxK); SPACE: O(N) [Not the best solution, yet. We will optimize later]
        count = {}
        res = []

        # Using a dict to count
        # Can also use count = Counter(nums) from the collections import
        for n in nums:
            count[n] = 1 + count.get(n,0)
            
        # We need top k elements, so we are looping in that range
        for top in range(k):
           # Maintaning a max count that we encounter of each key in the dict while looping
           maxCount = 0
           # Number with the highest count in a given iteration
           best_num = None
           
           # count.items() returns a view of all (key, value) pairs inside the count dictionary, letting you loop over both the key and its value at the exact same time.

           # count.keys() and count.values() returns keys and values respectively
           for num, freq in count.items():

            # Updating the maxCount & best_num when we encounter a number with higher frequency
            if freq > maxCount:
                maxCount = freq
                best_num = num

            # Appending the number with highest count to the result & deleting it from the dict
            # We must delete it from the dict or else so we encounter the next highest number, up to k-highest
            # THE APPENDING AND DELETION MUST BE DONE OUTSIDE THE LOOP THAT COUNTS OR ELSE WE WILL HAVE A DICTIONARY THAT KEEPS CHANGING IN SIZE, THROWING ERRORS
           res.append(best_num)
           del count[best_num]

        return res
