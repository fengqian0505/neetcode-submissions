# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        result = []

        if not root:
            return result

        q = deque()
        q.append(root)
        level_cnt = 1
        level = []

        while q:
            node = q.popleft()
            level.append(node.val)
            level_cnt -= 1
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

            if level_cnt == 0:
                result.append(level)
                level = []
                level_cnt = len(q)

        return result
        