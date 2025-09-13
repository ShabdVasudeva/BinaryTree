#include <iostream>
#include "BinaryTree.hpp"
#include <vector>

using namespace std;

int main()
{
    vector<int> preorder = {1,2,-1,-1,3,4,-1,-1,5,-1,-1};
    Node* root = buildTree(preorder);
    cout << "Preorder: ";
    print_tree(root, PREORDER);
    cout << "Postorder: ";
    print_tree(root, POSTORDER);
    cout << "Inorder: ";
    print_tree(root, INORDER);
    cout << "Levelorder: ";
    print_tree(root, LEVELORDER);
    return 0;
}

/*

Expected output of above program:

Preorder: 1 2 3 4 5 
Postorder: 2 4 5 3 1 
Inorder: 2 1 4 3 5 
Levelorder: 1 2 3 4 5 

*/