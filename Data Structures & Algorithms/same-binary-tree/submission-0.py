# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        self.duplicate = True

        def dfs(curr, dup):
            if not curr and not dup:
                return
            if not curr or not dup or curr.val != dup.val:
                self.duplicate = False
                return
            dfs(curr.left, dup.left)
            dfs(curr.right, dup.right)
        dfs(p,q)
        return self.duplicate