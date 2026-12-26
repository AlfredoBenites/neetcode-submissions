# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return False
        
        ans = True

        def dfs(node, upper, lower):
            if not node:
                return
            
            nonlocal ans
            if node.val <= lower or node.val >= upper:
                ans = False
            
            dfs(node.left, node.val, lower)
            dfs(node.right, upper, node.val)
        
        dfs(root, float('inf'), float('-inf'))

        return ans