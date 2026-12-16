# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        curr=head
        prev = None
        # REVERSING A LINKED LIST ITERATIVELY
        # While the current node is not null
        while curr:
            """
            A singly linked list can only be traversed in the forward direction.
            So, we need to reverse the pointers one by one, as we traverse.
            STEPS (1 to 4 inside while curr: loop):
            1) Save the right side of the current node (curr.next AKA rest of the list) to a temporary variable (next_node)
            2) Assign prev to curr.next (At this point, the LL will be pointing backwards)
            3) Assign the current node (curr) to prev. We shall be returning prev at the end.
            4) Assign the remaining part of the list (next_node) to curr.
            5) Return prev outside the while loop
            """
            next_node = curr.next # Step 1
            curr.next = prev # Step 2
            prev = curr # Step 3
            curr = next_node # Step 4
        return prev
