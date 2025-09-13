import sys
sys.path.append(r"C:\Users\Shabd\IdeaProjects\File_Handling\python")
from BinaryTree import *

preorder = [1,2,-1,-1,3,4,-1,-1,5,-1,-1]
root = build_tree(
    preorder = preorder
)
print("Preorder:", end=" ")
print_tree(
    root = root,
    mode = Mode.PREORDER
)
print("Postorder:", end=" ")
print_tree(
    root = root,
    mode = Mode.POSTORDER
)
print("Inorder:", end=" ")
print_tree(
    root = root,
    mode = Mode.INORDER
)
print("Levelorder:", end=" ")
print_tree(
    root = root,
    mode = Mode.LEVELORDER
)


"""
Expected output of the above program:

Preorder: 1 2 3 4 5 
Postorder: 2 4 5 3 1 
Inorder: 2 1 4 3 5 
Levelorder: 1 2 3 4 5 


"""