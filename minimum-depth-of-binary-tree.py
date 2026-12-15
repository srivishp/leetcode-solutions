# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        # Base case, if root is None
        if root is None:
            return 0
            
        # SIMILAR TO MAX DEPTH PROBLEM
        # self.minDepth(root.left/right) will traverse till the end of the node and trace back up, counting the depth. Already addressed in the MAX DEPTH problem
        left_depth = self.minDepth(root.left)
        right_depth = self.minDepth(root.right)

        # Adding 1 to account for the position of root
        """
        # We also need to account for non-existent nodes, because doing a min() will return 0, even though there is a subtree on the other node. Therefore, we must return the right subtree when left nodes are absent & vice versa
        """
        if not left_depth:
            return 1 + right_depth
        elif not right_depth:
            return 1 + left_depth

        return 1 + min(left_depth, right_depth)
