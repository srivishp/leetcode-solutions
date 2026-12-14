# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        # Base cases, comparing node positions and values of nodes
        # If both nodes in p and q are null, then the trees are same, so we return true
        if not p and not q:
            return True
        # If either the nodes are not same or their values are not the same, we return false
        if not p or not q or p.val != q.val:
            return False
        # Recursive step: Passing both left and right subtrees through this function to check the above base cases
        # Here, we use AND because we want to know if left and right cases are true, only then we do recursion
        # If they're different, then "left AND right" will be false, and we return false
        return (self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right))
