# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # res = []
        # setup q as deque and append root
        # while q:
            # count how many element in the q = number of node in each level = n
            # popleft n-1 times -> the last one is the rightmost one -> append node.val
        # return res

        if not root:
            return []

        res = []
        q = deque([root])
        while q:
            n = len(q)
            print(q)

            for i in range(n-1):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            node = q.popleft()
            res.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        return res
