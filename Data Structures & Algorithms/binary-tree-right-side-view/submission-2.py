# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []

        res = []
        q = deque([root])

        while q:
            n = len(q)
            # pop all nodes in the current level
            for i in range(n):
                node = q.popleft()
                if i == 0: # if it's the rightmost, append to the res
                    res.append(node.val) 
                if node.right:
                    q.append(node.right)
                if node.left:
                    q.append(node.left)

        return res
