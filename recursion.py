class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

def preorder_list(node):
    if node is None:
        return []
    return [node.val] + preorder_list(node.left) + preorder_list(node.right)

def inorder_list(node):
    if node is None:
        return []
    return inorder_list(node.left) + [node.val] + inorder_list(node.right)

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)
root.left.right = Node(5)
