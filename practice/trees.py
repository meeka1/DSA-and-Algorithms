class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self, child):
        child.parent = self
        self.children.append(child)

    def print_data(self):
        print(self.data)
        for child in self.children:
            child.print_data()


def build_product_tree():
    root = TreeNode("Electronics")

    laptop = TreeNode("Laptop")
    laptop.add_child(TreeNode("Mouse"))
    laptop.add_child(TreeNode("ThinkPad"))
    laptop.add_child(TreeNode("Macbook"))

    root.add_child(laptop)
    print(root.print_data())


if __name__ == "__main__":
    build_product_tree()
