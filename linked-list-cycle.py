# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # FLOYD'S TORTOISE & HARE ALGORITHM
        """
        We'll have one slow pointer and one fast pointer. Slow moves by one step, fast moves by two steps.
        If fast ever meets slow, it means a cycle exists.
        If fast becomes null (tail of the linked list), no cycle exists.
        We can use a hash map/set but it will be O(n) memory and lengthier code.
        This algo can solve it with O(1), constant, memory
        """
        slow, fast = head, head

        # Checking if the fast pointer is not null
        while fast and fast.next:
            slow = slow.next # slow moves 1 step
            fast = fast.next.next # fast moves 2 steps
            if slow == fast:
                # Cycle exists
                return True
        return False
