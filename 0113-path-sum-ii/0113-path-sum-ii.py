# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> list[list[int]]:
        result = []
        path = []
        
        def dfs(node: TreeNode | None, remaining: int) -> None:
            if not node:
                return
            
            path.append(node.val)
            remaining -= node.val
            
            if not node.left and not node.right and remaining == 0:
                result.append(path[:])
            else:
                dfs(node.left, remaining)
                dfs(node.right, remaining)
                
            path.pop()
            
        dfs(root, targetSum)
        return result