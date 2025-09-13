from collections import deque
from enum import Enum, auto

class Mode(Enum):
    PREORDER = auto()
    INORDER = auto()
    POSTORDER = auto()
    LEVELORDER = auto()

class Node:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

_idx = -1

def build_tree(preorder):
    global _idx
    _idx += 1
    if _idx >= len(preorder) or preorder[_idx] == -1:
        return None
    root = Node(preorder[_idx])
    root.left = build_tree(preorder)
    root.right = build_tree(preorder)
    return root

def preorder_traversal(root):
    if root is None:
        return
    print(root.data, end=' ')
    preorder_traversal(root.left)
    preorder_traversal(root.right)

def inorder_traversal(root):
    if root is None:
        return
    inorder_traversal(root.left)
    print(root.data, end=' ')
    inorder_traversal(root.right)

def postorder_traversal(root):
    if root is None:
        return
    postorder_traversal(root.left)
    postorder_traversal(root.right)
    print(root.data, end=' ')

def levelorder_traversal(root):
    if root is None:
        return
    q = deque([root])
    while q:
        current = q.popleft()
        print(current.data, end=' ')
        if current.left:
            q.append(current.left)
        if current.right:
            q.append(current.right)

def print_tree(root, mode=Mode.PREORDER):
    if mode == Mode.PREORDER:
        preorder_traversal(root)
    elif mode == Mode.INORDER:
        inorder_traversal(root)
    elif mode == Mode.POSTORDER:
        postorder_traversal(root)
    elif mode == Mode.LEVELORDER:
        levelorder_traversal(root)
    print()
