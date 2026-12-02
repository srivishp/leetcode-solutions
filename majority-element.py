class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count={}
        result=0
        maxCount=0

        for n in nums:
            # get() is a built-in dictionary method used to safely retrieve the value for a given key without crashing your program if the key is missing
            #• key (Required). The key name you want to look up.
            # default_value (Optional). The value to return if the key does not exist. If you leave this blank, it defaults to None
            # here we are adding the number to the hash map
            count[n] = 1+ count.get(n ,0)
            if count[n] > maxCount:
                #if a number is occurring more than max count then
                # assigin that number to the result
                result = n
            else:
                result
            # Updating max count on each pass of the for loop so we have the latest value of max count
            # We do that by comparing the occurrence of the current number and the max count and picking the highest
            maxCount = max(count[n], maxCount)
        return result
        
