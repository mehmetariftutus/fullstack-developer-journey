class AVLNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if node is None:
            return 0

        return node.height

    def get_balance(self, node):
        if node is None:
            return 0

        return (
            self.get_height(node.left)
            - self.get_height(node.right)
        )

    def left_rotate(self, z):
        y = z.right
        T2 = y.left

        # Rotation
        y.left = z
        z.right = T2

        # Update heights
        z.height = 1 + max(
            self.get_height(z.left),
            self.get_height(z.right)
        )

        y.height = 1 + max(
            self.get_height(y.left),
            self.get_height(y.right)
        )

        return y

    def right_rotate(self, z):
        y = z.left
        T2 = y.right

        # Rotation
        y.right = z
        z.left = T2

        # Update heights
        z.height = 1 + max(
            self.get_height(z.left),
            self.get_height(z.right)
        )

        y.height = 1 + max(
            self.get_height(y.left),
            self.get_height(y.right)
        )

        return y

    def insert(self, node, data):

        # Normal BST insertion
        if node is None:
            return AVLNode(data)

        if data < node.data:
            node.left = self.insert(node.left, data)
        else:
            node.right = self.insert(node.right, data)

        # Update height
        node.height = 1 + max(
            self.get_height(node.left),
            self.get_height(node.right)
        )

        # Balance factor
        balance = self.get_balance(node)

        # LL
        if balance > 1 and data < node.left.data:
            return self.right_rotate(node)

        # RR
        if balance < -1 and data > node.right.data:
            return self.left_rotate(node)

        # LR
        if balance > 1 and data > node.left.data:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # RL
        if balance < -1 and data < node.right.data:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

tree = AVLTree()

root = None

numbers = [50, 20, 70, 10, 30, 60, 80]

for num in numbers:
    root = tree.insert(root, num)

print(root.data)
print(root.height)
print(tree.get_balance(root))