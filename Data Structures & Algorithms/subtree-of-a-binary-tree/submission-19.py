# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def serialize(self, root: Option[TreeNode]) -> str:
        res = []

        def dfs(node):
            if node is None:
                res.append("$#")
                return

            res.append("$")
            res.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return "".join(res)

    def z_function(self, s: str) -> list:
        n = len(s)
        z = [0] * n
        l = r = 0

        for i in range(1, n):
            if i < r:
                z[i] = min(r - i, z[i - l])

            while i + z[i] < n and s[i + z[i]] == s[z[i]]:
                z[i] += 1

            if i > r:
                l = i
                r = i + z[i]
        
        return z        

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        serialized_root = self.serialize(root)
        serialized_subroot = self.serialize(subRoot)
        combined = serialized_subroot + "|" + serialized_root

        z_values = self.z_function(combined)
        sub_len = len(serialized_subroot)

        for i in range(sub_len + 1, len(combined)):
            if z_values[i] == sub_len:
                return True

        return False