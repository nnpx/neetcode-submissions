# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # if both None -> True
        # if one None -> False
        # if both exist and unequal value -> False
        # otherwise, isSametree(left) and isSameTree(right)

        if not p and not q:
            return True
        if (not p and q) or (not q and p):
            return False
        if p and q and p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)