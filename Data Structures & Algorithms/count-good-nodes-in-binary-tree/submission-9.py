# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.dfs(root, -101)

    def dfs(self, node: TreeNode, maxSoFar: int) -> int:
        if not node:
            return 0
        left, right = node.left, node.right
        if node.val >= maxSoFar: #good
            return 1 + self.dfs(left, node.val) + self.dfs(right, node.val)
        return self.dfs(left, maxSoFar) + self.dfs(right, maxSoFar)
        
        
        

        
