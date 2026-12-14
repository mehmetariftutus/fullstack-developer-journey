class RBNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.parent = None
        self.color = "RED"
class RedBlackTree:
    def __init__(self):
        self.root = None
    def left_rotate(self, x):

        y = x.right

        x.right = y.left

        if y.left:
            y.left.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y

        elif x == x.parent.left:
            x.parent.left = y

        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, x):

        y = x.left

        x.left = y.right

        if y.right:
            y.right.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y

        elif x == x.parent.right:
            x.parent.right = y

        else:
            x.parent.left = y

        y.right = x
        x.parent = y
    def insert(self, data):
        new_node = RBNode(data)
        if self.root is None:
            self.root = new_node
            self.root.color = "BLACK"
            return

        current = self.root
        parent = None
        while current:
            parent = current

            if data < current.data:
                current = current.left
            else:
                current = current.right

        new_node.parent = parent
        if data < parent.data:
            parent.left = new_node
        else:
            parent.right = new_node

        self.fix_insert(new_node)

    def fix_insert(self, node):

        while node != self.root and node.parent.color == "RED":

            parent = node.parent
            grandparent = parent.parent

            if parent == grandparent.left:
                uncle = grandparent.right

                if uncle and uncle.color == "RED":
                    parent.color = "BLACK"
                    uncle.color = "BLACK"
                    grandparent.color = "RED"

                    node = grandparent
                else:
                    if node == parent.right:
                        node = parent
                        self.left_rotate(node)
                    parent.color = "BLACK"
                    grandparent.color = "RED"

                    self.right_rotate(grandparent)
            else:
                uncle = grandparent.left

                if uncle and uncle.color == "RED":
                    parent.color = "BLACK"
                    uncle.color = "BLACK"
                    grandparent.color = "RED"

                    node = grandparent
                else:
                    if node == parent.left:
                        node = parent
                        self.right_rotate(node)
                    parent.color = "BLACK"
                    grandparent.color = "RED"

                    self.left_rotate(grandparent)
        self.root.color = "BLACK"

tree = RedBlackTree()

tree.insert(10)
tree.insert(5)
tree.insert(15)
tree.insert(2)

print(tree.root.data)
print(tree.root.color)

print(tree.root.left.data)
print(tree.root.left.color)

print(tree.root.right.data)
print(tree.root.right.color)

print(tree.root.left.left.data)
print(tree.root.left.left.color)