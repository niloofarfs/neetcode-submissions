# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        levels = []

        current = []
        if root:
            current.append(root)

        while current:
            vals = []
            for j in current:
                vals.append(j.val)

            levels.append(vals)

            tmp = []
            for i in current:
                if i.left:
                    tmp.append(i.left)
                if i.right:
                    tmp.append(i.right)
            current = tmp

        return levels

            

