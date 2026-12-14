# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:

        # Base case, if root itself is null
        # If the tree itself is null then it is symmetric with itself, technically
        if not root:
            return True

        # We need the inner function isSame because the OG function is only taking one parameter ie root
        # But, we need to check left and right sides so we need two parameters
        # LEFTY AND RIGHTY ARE SUBTREE NODES (while comparing the mirror images for symmetry)
        def isSame(lefty, righty):

            # Checking if lefty and righty are both null or not
            if not lefty and not righty:
                return True
            if not lefty or not righty:
                return False

            # If the values of lefty and righty are equal only then the isSame() will be passed into the recursion
            # or else it will return false
            # lefty and righty part of our isSame function. left and right are the actual nodes
            # We are checking the mirror image here, that is why we need to pass isSame() that way below
            # .LEFT AND .RIGHT ARE POINTERS (they are child pointers on the current node of the subtree)
            return (lefty.val == righty.val and isSame(lefty.left, righty.right) and isSame(lefty.right, righty.left))
        
        # Passing the actual node's left and right positions
        return isSame(root.left, root.right)
