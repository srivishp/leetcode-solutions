class Solution:
    def isValid(self, s: str) -> bool:
        pStack = []
        i =0

        for i in range(len(s)):
            if s[i] == "(" or s[i] == "[" or s[i] == "{":
                pStack.append(s[i])
            else:
                # if not pStack: literally translates to: "If pStack is empty..."
                # Calling pStack.pop() on an empty list throws an IndexError: pop from empty list. Checking if not pStack: first ensures .pop() only runs when at least one item is inside
                if not pStack:
                    return False
                top = pStack.pop()
                if s[i] == ")" and top != "(":
                    return False
                if s[i] == "]" and top != "[":
                    return False
                if s[i] == "}" and top != "{":
                    return False
        return len(pStack) == 0
