# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        curr = head

        # Checking if curr and curr.next exist and only then enter the loop
        while curr and curr.next:
            if curr.val == curr.next.val:
                # In linked lists, if a node doesn't have a pointer pointing into it
                # It is considererd out of the chain, Python Garbage Collector automatically deletes them
                # ALSO, curr.next is the pointer, not the node itself.
                # In linked lists, any addition,deletion or sorting happens by playing with pointers and which node they point to
                curr.next = curr.next.next
                """
                So in this example
                1>1>2
                A>B>C
                curr is at A
                curr.next = curr.next.next means A>C
                B also points to C B>C, but as mentioned, if nothing points INTO a node, that node is deleted
                So right now it is:
                1>2     1>2 (the other 1)
                A>C     B>C (B is left hanging with just an outgoing pointer so it is removed automatically)
                """
            else:
                # Here, if we find the values of nodes to be different, we move to the next node
                curr = curr.next
        # The entry point into any linked list is the HEAD. So to return a linked list we must return the HEAD
        # Also we have to assign curr = head, so that the head remians intact
        # And all the processing is done with the curr
        return head
