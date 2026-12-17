class Tree_node():
    def __init__(self,data):
        self.data = data
        self.left_child = None
        self.right_child = None


def in_order_traversal(root):
    if root.left_child:
        in_order_traversal(root.left_child)
    print(root.data)
    if root.right_child:
        in_order_traversal(root.right_child)

root = Tree_node(15)
root.left_child = Tree_node(10)
root.right_child = Tree_node(20)
root.left_child.left_child = Tree_node(5)
root.right_child.right_child = Tree_node(24)
root.right_child.left_child = Tree_node(17)
root.left_child.right_child = Tree_node(12)

in_order_traversal(root)