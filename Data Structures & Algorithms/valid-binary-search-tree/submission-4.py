# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # bfs
        # set up q and append (root, -inf, inf)
        # while q
            # pop into node, lower, upper
            # check if node exist so that we dont have to check the root and the node.left, node.right before appending
            # check if lower < node.val < upper. if not -> return False. if yes -> append its child

        q = deque([ (root, float("-inf"), float("inf")) ])
        while q:
            node, lower, upper = q.popleft()
            if not node:
                continue
            if not (lower < node.val < upper):
                return False
            
            q.append((node.left, lower, node.val))
            q.append((node.right, node.val, upper))

        return True

        