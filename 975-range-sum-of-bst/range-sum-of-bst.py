# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        def calcSum(node):
            if node is None:
                return 0
            left = calcSum(node.left)
            right = calcSum(node.right)
            if low <= node.val <= high:      # check THIS node only
                return node.val + left + right
            else:
                return left + right       
            
        return calcSum(root)