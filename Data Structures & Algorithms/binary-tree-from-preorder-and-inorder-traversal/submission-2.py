# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_hash_map = {} # {val: index} to remove the list.index(val)
        for i, val in enumerate(inorder):
            inorder_hash_map[val] = i

        self.pre_i = 0 # global var used for both root.left and root.right

        def dfs(in_l, in_r): # in_l is left index of inorder list, in_r is right index
            if in_l > in_r: # tell when to stop the recursion
                return None

            root = TreeNode(preorder[self.pre_i])
            self.pre_i += 1
            mid = inorder_hash_map.get(root.val)
            root.left = dfs(in_l, mid-1) # in_l and in_r just like index when do index slicing
            root.right = dfs(mid+1, in_r)  # After root.left finishes, self.pre_idx is forward past left-subtree node and now at the start of the right subtree.

            return root

        return dfs(0, len(inorder)-1)
        