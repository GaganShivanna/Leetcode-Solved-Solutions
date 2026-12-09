# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, maxVal):
            if not node:
                return 0
            good = 1 if node.val >= maxVal else 0
            maxVal = max(node.val, maxVal)

            good += dfs(node.left, maxVal)
            good += dfs(node.right, maxVal)
            return good

        return dfs(root, root.val)