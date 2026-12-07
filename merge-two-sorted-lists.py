# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # In linked lists, we assign the nodes to the pointers but we don't assign the values (like in arrays ie lists)
        # First we will create a placeholder node called dummy. Similar to creating a temp array or a result array
        dummy = ListNode()
        # Then we will assign the dummy to a currentNode variable curr. We will perform all operations on curr
        # So that the dummy, which will point to the head of the LL, will remain untouched
        curr =dummy

        # Checking whether both the lists are non-null
        while list1 and list2:
            if list1.val > list2.val:
                # If the value in list2 is less than value in list1
                # We tell the curr.next (pointer to the next node) to point to the node in list2
                curr.next = list2
                # then we move on to the next node in list2
                list2 = list2.next # LL equivalent to i += 1 that we do in lists/arrays
            else:
                # Same logic as above, but for list1
                curr.next = list1
                list1 = list1.next

            # After we compare the nodes in both the LLs and assign the correct node to the pointer
            # We move to the next node in the output LL
            curr = curr.next

        # After all the comparisons, we are doing one last check to see if either linked list is still non-null
        # Basically, we're checking if we have run out of nodes in either of the lists
        if list1:
            # If a list still has remaining nodes, we simply point our curr.next to that list
            # The remaining nodes will already be sorted because we are merging two sorted LLs
            curr.next = list1
        if list2:
            curr.next = list2
        
        # Since the dummy was unchanged and it points to the HEAD of our output LL, we simply return it
        return dummy.next
        
