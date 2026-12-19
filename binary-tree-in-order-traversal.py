# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        
        # DEPTH FIRST SEARCH
        
        """
        PRE-ORDER TRAVERSAL (Root>Left>Right)
        IN-ORDER TRAVERSAL (Left>Root>Right)
        POST-ORDER TRAVERSAL (Left>Right>Root)
        
        In the code below, everytime we reach the line "inorder(...)", the function is paused and a new one is executed for the current value. That is how recursion works.
        Every new execution of the function considers that node to be the root and process the value. 
        We can change the order of traversal by changing the order of the three lines as mentioned below in the code block.

        It sounds slow and complex but actually takes O(n) time.

        However, if the tree is very large, or worse, has 1000 nodes only on the left (skewed tree), we may hit the memory limit of Python and we'll get a recursion error. The constraint for this problem, number of nodes = [0,100], avoids this.

        But in general, to avoid such memory errors, we use a while loop, which is iterative, along with a call stack and a pointer. 
        """
        # result=[]
        # # RECURSIVE SOLUTION
        # def inorder(root):
        #     # If the root doesn't exist, we just return
        #     if not root:
        #         return
        #     # We can shuffle the left, right and val order to change the traversal order
        #     # WE NEED TO DO IN-ORDER TRAVERSAL
        #     inorder(root.left) # Left
        #     result.append(root.val) # Root
        #     inorder(root.right) # Right
        # inorder(root)

        # return result

        # ITERATIVE SOLUTION WITH A STACK, POINTER AND WHILE LOOP
        result=[]
        stack=[]
        # Pointer similar to Linked List
        curr=root

        # This code works similar to the recursive solution but doesn't hog memory, as there are no functions that are paused in time.
        # Instead of running entire functions, we are using a stack. So less memory is consumed.
        while curr or stack:
            while curr:
                # We must only append the pointer to the stack
                stack.append(curr)
                curr = curr.left # Left
            curr = stack.pop()
            # Only the result array must contain the actual values
            result.append(curr.val) # Root
            curr = curr.right # Right
        return result
