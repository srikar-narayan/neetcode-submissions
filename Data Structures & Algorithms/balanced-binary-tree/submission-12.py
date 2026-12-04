# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.height(root) != -1
         

    def height(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return 0 # negative = not balanced
        #short circuit
        left = self.height(root.left)
        if left == -1:
            return -1

        right = self.height(root.right)
        if right == -1:
            return -1
            
        if -1 <= left - right <= 1:
            return 1 + max(left, right)
        return -1
        

