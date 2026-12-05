# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # bfs
        queue = deque([p, q])
        while queue:
            p = queue.popleft()
            q = queue.popleft()
            if not q and not p:
                continue
            elif (not p and q) or (not q and p):
                return False
            elif p.val != q.val:
                return False
            else:
                queue.append(p.left)
                queue.append(q.left)
                queue.append(p.right)
                queue.append(q.right)
        return True
