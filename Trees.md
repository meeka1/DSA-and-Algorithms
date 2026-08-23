### Trees

Tree is a graph without cycles.

Tree is a hierarchical data structure consisting of:
- Node: a basic unit of a tree containing a value or data and pointers to its children;
- Edge: a connection between two nodes in a tree;
- Root: a topmost node of a tree that has no parent;
- Leaf: a node with no children;
- Parent: a node that has one or more child nodes;
- Child: a node directly connected to another node and is below another node;
- Siblings: a node that shares the same parent;
- Depth: a number of edges from root to a particular node;
- Height: a number of edges from a node to the leaf node. The height of a node is the length of the longest downward path to a leaf from that node

#### Types
- Binary tree;
- Binary search tree;
- Balanced tree;
- AVL tree;
- Red-black tree;
- N-ary or Generic tree;
- Other trees;

-----

#### Binary Tree
Binary Tree is a tree where every node has at most 2 child notes;

- Breadth First Search;
- Depth First Search;
    - In order traversal;
    - Pre order traversal;
    - Post order traversal;

In order traversal - when you first enter left subtree, then root node, then right subtree
Pre order traversal - you visit root node first, then left subtree, then right subtree
Post order traversal - you visit left subtree first, then right subtree, then root node


Python script of BST:
```
class BinaryTreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def add_child(self, data):
        # avoiding duplicates
        if data == self.data:
            return

        if data < self.data:
            # add data in left subtree
            if self.left:
                self.left.add_child(data)
            else:
                self.left = BinaryTreeNode(data)
        else:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BinaryTreeNode(data)

    def in_order_traversal(self):
        elements = []

        # visit left subtree
        if self.left:
            elements += self.left.in_order_traversal()

        # visit root node
        elements.append(self.data)

        # visit right subtree
        if self.right:
            elements += self.right.in_order_traversal()

        return elements

def build_tree(elements):
    root = BinaryTreeNode(elements[0])

    for elem in elements[1:]:
        root.add_child(elem)

    return root
```

#### Deleting a node from a tree
1. Delete node with no child;
2. Delete node with one child;
3. Delete node with two children

#### Deleting a node with two children
First approach:
- Find a minimum element from the right subtree and copy that element 

Second approach:
- Find a maximum element from the left subtree and copy that element

