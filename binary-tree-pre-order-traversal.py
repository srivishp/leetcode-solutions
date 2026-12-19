# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        # PRE-ORDER TRAVERSAL: Root>Left>Right [This is also the order/priority in which we record values]

        # RECURSIVE METHOD

        # result = []
        # def preorder(root):
        #     # return just exits returning None, which is what we want for null nodes
        #     if not root: 
        #         return
        #     result.append(root.val)
        #     preorder(root.left)
        #     preorder(root.right)
        
        # preorder(root)
        # return result

        # ITERATIVE METHOD
        result = []
        stack = []
        # pointer
        curr = root

        # While curr or stack is not empty
        while curr or stack:
            while curr:
                result.append(curr.val) # Root: record on the way down
                stack.append(curr) # Save pointer so we can visit .right later
                curr = curr.left # Left: keep diving
            curr = stack.pop() # Backtrack to an ancestor
            curr = curr.right # Right: move to its right subtree

        return result
        
