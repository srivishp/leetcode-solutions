# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        # Creating a dummy/sentinel node as placeholder, with the given LL class definition
        dummy = ListNode()
        curr = dummy # using curr pointer so that dummy is untouched
        carry = 0

        # Here we need to include the check for carry because of edge cases
        # Edge case: 7 + 8 = 15, the final answer depends on the existence of carry or else the LL will just return 5
        while l1 or l2 or carry:
            # Setting the values of the nodes if non-null, else 0
            v1 = l1.val if l1 else 0
            v2 = l2.val if l2 else 0

            # Doing the addition of two digits
            val = v1 + v2 + carry

            # If val is two digits like 4 + 6 = 10, we need to get the carry
            # If val > 10, like 5 + 7 = 12, we need the ones place in val

            carry = val // 10 # returns only the integer for carry
            val = val % 10 # returns the ones place
            # inserting this newly computed val to the next node, calculations are done when curr is a node behind
            curr.next = ListNode(val)

            # Updating the pointers and moving to the next digits
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        
        # Returning the untouched dummy
        # Here we need to return dummy.next because at the start dummy is 0, which is a leading zero
        # Returning dummy will return the leading zero as well and it will fail the test case
        return dummy.next
