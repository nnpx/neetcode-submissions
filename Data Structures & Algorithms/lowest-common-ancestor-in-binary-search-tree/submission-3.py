# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # if not root or not p or not q -> return None
        # if one of p.val and q.val is <= root.val <= one of the p.val and q.val -> return root
        # if both less than root.val -> return self.lowestCommonAncestor(root.left, p, q)
        # if both more than root.val -> return self.lowestCommonAncestor(root.right, p, q)

        if not root or not p or not q:
            return None

        if min(p.val, q.val) <= root.val <= max(p.val, q.val):
            return root
        elif p.val < root.val and q.val < root.val:
            return self.lowestCommonAncestor(root.left, p, q)
        elif p.val > root.val and q.val > root.val:
            return self.lowestCommonAncestor(root.right, p, q)
