# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        # Base case, if root is null then there is no tree and the depth is 0
        if root == None:
            return 0
        # Using DFS. We are going to use recursion as the first method.
        """
        # root.left / root.right are just memory addresses to the child nodes.
        
        # Calling maxDepth pauses here, follows the address down to None (because recursion), and waits for the child subtrees to pass their depths back up.
        
        # The computer does a lot of counting, the "how" is not important to us 
        """
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)

        # Here we need to consider the position of the root as well so we add 1
        return 1 + max(left_depth, right_depth)
