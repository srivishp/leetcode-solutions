class Solution:
    def mySqrt(self, x: int) -> int:
        l = 0
        r = x
        m = 0
        # Using a result variable so that we can assign m to it if needed
        # For flexibility, instead of returning m because it changes on each pass
        result = 0

        if x < 2:
            return x
        # Here it is tempting to use a for loop but instead we should use a while l<=r:
        # this is to ensure that the left and right pointers have not crossed each other
        # Because that is key for Binary Search

        # for i in range(0,x):
        while l <= r:
            m = (l + r) // 2
            if m * m > x:
                r = m - 1
            elif m * m < x:
                l = m + 1
                # Assigning m to result here because we are looking for a square root rounded DOWN
                result = m
            else:
                # If m is the square root then we are returning it directly
                return m
        return result
        
