# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        return self.height(root) != -3
         

    def height(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return 0 # negative = not balanced
        left, right = self.height(root.left), self.height(root.right)
        if left >= 0 and right >= 0 and (-1 <= left - right <= 1):
            return 1 + max(left, right)
        return -3
        

