# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        #POST ORDER TRAVERSAL: Left>Right>Root
        result = []
        def postorder(root):
            # Base case for empty node
            if not root:
                return
            postorder(root.left)
            postorder(root.right)
            result.append(root.val)
    
        # Function call must be outside the function    
        postorder(root)
        return result
