class BinarySearchTree:
    class _DuplicateException(Exception):
        pass
    class _Node:
        def __init__(self, value = None, parent = None, left = None, right = None):
            self.value = value
            self.parent = parent
            self.left = left
            self.right = right

    def __init__(self, value = None):
        self.root = self._Node(value)

    def update_node(self, value, target_node: _Node) -> None:
        target_node.value = value

    def insert(self, value: int, node: _Node = None) -> None:
        """Insert value into the tree, will be placed in order, worse case of O(n) and avg case of O(log n)"""

        # If root is empty assign it insert
        if self.root is None:
            self.root = self._Node(value)
            return

        # Set starting point to root
        if node is None:
            node = self.root

        if value == node.value:
            raise self._DuplicateException("Cannot insert duplicate value")
        # Check witch bond to follow, left for less than parent
        if value < node.value:
            # if leaf node found set new node and value
            if node.left is None:
                node.left = self._Node(value, parent = node)
                return
            else:
                # continue recursion
                self.insert(value, node.left)
        # Check witch bond to follow, right for greater than parent
        if value > node.value:
            # if leaf node found set new node and value
            if node.right is None:
                node.right = self._Node(value, parent = node)
                return
            else:
                # continue recursion
                self.insert(value, node.right)

    def remove(self, value: int = None, node: _Node = None) -> None:
        """Remove the value from the tree"""
        if node is None:
            node = self.seek(value, self.root)
        if node is None:
            raise IndexError("Value not found")
        if self.is_root(node):
            successor = self.find_min(node.right)
            self.remove(node = successor)
            successor.right = node.right
            successor.left = node.left
            self.root.left = None
            self.root.right = None
            self.root = successor

        else:
            # If not kids find what side to kill self from
            if node.left is None and node.right is None:
                # If on right set to None removing Node from tree
                if node.value > node.parent.value:
                    node.parent.right = None
                # If on left remove Node from left
                elif node.value < node.parent.value:
                    node.parent.left = None
            # If node has left node but no right
            elif node.left is not None and node.right is None:
                # If left node is smaller than parent node set as new left node
                if node.left.value < node.parent.value:
                    node.parent.left = node.left
                else:
                    # If greater replace old node with left node on right
                    node.parent.right = node.left
            # If node right exist but left does not
            elif node.right is not None and node.left is None:
                # If right is smaller than parent node place left
                if node.right.value < node.parent.value:
                    node.parent.left = node.right
                # If right node is bigger than set to right
                else:
                    node.parent.right = node.right
            # if both left and right exist
            elif node.left is not None and node.right is not None:
                # find min of right subtree
                successor = self.find_min(node.right)
                # Disconnect successor from old position
                self.remove(node = successor)
                # find where successor belongs with nodes parent

                if successor.value > node.parent.value:
                    node.parent.right = successor
                else:
                    node.parent.left = successor
                # Set successor left to old node left
                successor.left = node.left
                # Set successor right to old node right
                successor.right = node.right

    def is_root(self, node) -> bool:
        if node == self.root:
            return True
        else:
            return False

    def seek(self, value, node) -> _Node | None:
        """Binary Tree search, worse case of O(n) and aveg case of O(log n)"""
        if node is None:
            return None
        if node.value == value:
            return node
        else:
            if value < node.value:
                return self.seek(value, node.left)
            elif value > node.value:
                return self.seek(value, node.right)
            else:
                return None

    def find_min(self, root) -> _Node:
        """Looks down leftmost part of passed node, inorder traversal, O(h) where h is the height of subtree"""
        if root.left is None:
            return root
        else:
            return self.find_min(root.left)

    def in_order(self, value, node) -> list:
        if node is None:
            return value

        self.in_order(value, node.left)
        value.append(node.value)
        self.in_order(value, node.right)

        return value