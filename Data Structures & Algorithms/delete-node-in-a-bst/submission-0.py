class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None
        
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            # Case 1 & 2: 0 or 1 child
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            
            # Case 3: 2 children (find inorder predecessor: max of left subtree)
            curr = root.left
            while curr.right:
                curr = curr.right
            
            # Copy the predecessor's value to the current node
            root.val = curr.val
            # Delete the duplicate predecessor node from the left subtree
            root.left = self.deleteNode(root.left, curr.val)
            
        return root
