# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        inorder_idx = {val: i for i, val in enumerate(inorder)}
        post_idx = len(postorder) - 1
        
        def build(in_left: int, in_right: int) -> TreeNode | None:
            nonlocal post_idx
            if in_left > in_right:
                return None
            
            root_val = postorder[post_idx]
            post_idx -= 1
            
            root = TreeNode(root_val)
            mid = inorder_idx[root_val]
            
            root.right = build(mid + 1, in_right)
            root.left = build(in_left, mid - 1)
            
            return root
            
        return build(0, len(inorder) - 1)