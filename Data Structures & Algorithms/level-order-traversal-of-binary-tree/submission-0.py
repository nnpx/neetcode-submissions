# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # set up q as deque
        # set up centralize ret list
        # while q
            # set up list for the current level
            # for a number of element in q
                # pop as node
                # append to list for current level -> pop left and right -> add to q
            # append level list to the  centralized ret list
        if not root:
            return []

        q = deque([root])
        ret_list = []

        while q:
            cur_level = []
            for i in range(len(q)):
                node = q.popleft()
                cur_level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ret_list.append(cur_level)
        return ret_list