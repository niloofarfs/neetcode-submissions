# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        rightSide = []
        
        currentLevel = []

        if root:
            currentLevel.append(root)

        while currentLevel:

            n = currentLevel[-1]
            rightSide.append(n.val)
            
            tmp = []
            for i in currentLevel:
                if i.left:
                    tmp.append(i.left)
                if i.right:
                    tmp.append(i.right)

            currentLevel = tmp

        return rightSide